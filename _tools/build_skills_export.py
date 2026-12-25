#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CheckNo / Laptop Agent Skills Exporter
--------------------------------------
Finds every Agent Skill (folder containing SKILL.md) on this Windows machine,
deduplicates versions by content hash, copies each unique version into a
portable archive folder on the Desktop, and writes Persian hand-off docs,
catalog (CSV/JSON) and a provenance report.

Designed for the 2026-12-25 export run (C:, D:, F: drives; D:\\Food excluded
per workspace policy). Can be re-run by a colleague on another Windows machine.
"""
from __future__ import annotations

import argparse
import collections
import csv
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import time
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# ---------------------------------------------------------------------------
# Policy / constants
# ---------------------------------------------------------------------------
USER_HOME = Path(os.environ.get("USERPROFILE", str(Path.home())))
ONEDRIVE_DESKTOP = USER_HOME / "OneDrive" / "Desktop"
DESKTOP = ONEDRIVE_DESKTOP if ONEDRIVE_DESKTOP.is_dir() else USER_HOME / "Desktop"
DEFAULT_DEST = DESKTOP / "skills"

# Workspace policy: never scan / copy these roots (DELIVA/Food is out of scope)
POLICY_EXCLUDED_ROOTS = [
    r"D:\Food",
    r"D:\Food - Copy",
]

# OS / synthetic folders not worth scanning
OS_SKIPPED_DIRS = {
    "windows", "$recycle.bin", "system volume information", "recovery",
    "onedrivetemp", "found.000", "$sysreset", "$winreagent",
    "documents and settings", "all users", "default user",
}

# Folder names that are never part of a portable skill payload
EXCLUDE_DIR_NAMES = {
    "node_modules", ".git", "__pycache__", ".venv", "venv", ".cache",
    ".mypy_cache", ".pytest_cache", ".ruff_cache", ".turbo", ".parcel-cache",
}

JUNK_FILE_NAMES = {".ds_store", "thumbs.db", "desktop.ini"}

SENSITIVE_NAMES = {
    ".env", ".netrc", ".npmrc", ".pypirc", ".git-credentials",
    "credentials.json", "secrets.json", "service-account.json",
    "id_rsa", "id_ed25519", "id_ecdsa", "id_dsa",
}
SENSITIVE_SUFFIXES = {
    ".pem", ".key", ".p12", ".pfx", ".jks", ".keystore", ".kdbx", ".ppk",
}
SAFE_ENV_EXAMPLES = {".env.example", ".env.sample", ".env.template"}

FRONTMATTER_RE = re.compile(r"^---\s*\r?\n(.*?)\r?\n---", re.DOTALL)
NAME_RE = re.compile(r"^name:\s*(.+)$", re.MULTILINE | re.IGNORECASE)
DESC_RE = re.compile(
    r"^description:\s*(.+?)(?=\r?\n[a-zA-Z_-]+:|\Z)",
    re.DOTALL | re.MULTILINE | re.IGNORECASE,
)

WINDOWS_RESERVED = {
    "CON", "PRN", "AUX", "NUL",
    *{f"COM{i}" for i in range(1, 10)},
    *{f"LPT{i}" for i in range(1, 10)},
}

ECOSYSTEM_LABELS = {
    "claude": "Claude Code / Claude",
    "codex": "OpenAI Codex",
    "antigravity": "Antigravity / Gemini",
    "vscode": "VS Code / Copilot",
    "ccswitch": "CC Switch",
    "lmstudio": "LM Studio",
    "zcode": "ZCode",
    "chatsteroids": "Chat On Steroids",
    "project": "Project / Workspace",
    "backup": "Backup / Recovery / Cache",
    "other": "Other / Unknown",
}

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def norm(p: str | Path) -> str:
    return os.path.normcase(os.path.abspath(str(p)))


def is_reparse(path: str) -> bool:
    try:
        st = os.lstat(path)
        attrs = getattr(st, "st_file_attributes", 0)
        return bool(attrs & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)) or stat.S_ISLNK(st.st_mode)
    except OSError:
        return True


def is_sensitive_file(name: str) -> bool:
    low = name.lower()
    if low in SAFE_ENV_EXAMPLES:
        return False
    if low in SENSITIVE_NAMES:
        return True
    if low.startswith(".env."):
        return True
    if low.startswith("id_rsa") or low.startswith("id_ed25519") or low.startswith("id_ecdsa"):
        return True
    if any(low.endswith(s) for s in SENSITIVE_SUFFIXES):
        return True
    return False


def parse_frontmatter(text: str, fallback_name: str) -> tuple[str, str]:
    name, desc = fallback_name, ""
    fm = FRONTMATTER_RE.match(text)
    if fm:
        block = fm.group(1)
        m = NAME_RE.search(block)
        if m:
            name = m.group(1).strip().strip('"').strip("'")
        d = DESC_RE.search(block)
        if d:
            desc = d.group(1)
    if not desc:
        body = FRONTMATTER_RE.sub("", text, count=1)
        for line in body.splitlines():
            s = line.strip().lstrip("#").strip()
            if s:
                desc = s
                break
    desc = " ".join(desc.split())
    desc = desc.strip('"').strip("'").lstrip("|>-").strip()
    return name[:150], desc[:1200]


def sanitize_slug(name: str) -> str:
    s = name.strip()
    s = re.sub(r"\s+", "-", s)
    s = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "-", s)
    s = re.sub(r"-{2,}", "--", s).strip(" .-")
    if not s:
        s = "skill"
    if s.upper() in WINDOWS_RESERVED:
        s = "_" + s
    if len(s) > 80:
        s = s[:80].rstrip(" .-")
    return s


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            b = f.read(1024 * 1024)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def collect_skill_files(folder: str):
    """
    Return (files, skipped_info) where files = [(rel_posix, full_path, size)].
    Nested skill folders (child dir with its own SKILL.md) are pruned so each
    skill is archived with only its own payload.
    """
    files = []
    skipped_dirs_junk = 0
    skipped_nested = 0
    skipped_links = 0
    skipped_junk_files = 0
    skipped_sensitive = []
    root = os.path.abspath(folder)

    for dirpath, dirnames, filenames in os.walk(root, topdown=True, followlinks=False):
        keep = []
        for d in dirnames:
            dp = os.path.join(dirpath, d)
            dl = d.lower()
            if dl in EXCLUDE_DIR_NAMES:
                skipped_dirs_junk += 1
                continue
            if is_reparse(dp):
                skipped_links += 1
                continue
            # nested skill directory -> independent skill, not part of parent payload
            try:
                if "SKILL.MD" in {x.upper() for x in os.listdir(dp)}:
                    skipped_nested += 1
                    continue
            except OSError:
                pass
            keep.append(d)
        dirnames[:] = keep

        for f in filenames:
            fp = os.path.join(dirpath, f)
            fl = f.lower()
            if fl in JUNK_FILE_NAMES:
                skipped_junk_files += 1
                continue
            if is_reparse(fp):
                skipped_links += 1
                continue
            if is_sensitive_file(f):
                skipped_sensitive.append(os.path.relpath(fp, root).replace("\\", "/"))
                continue
            try:
                size = os.path.getsize(fp)
            except OSError:
                continue
            rel = os.path.relpath(fp, root).replace("\\", "/")
            files.append((rel, fp, size))

    files.sort(key=lambda x: x[0].lower())
    info = {
        "skipped_junk_dirs": skipped_dirs_junk,
        "skipped_nested_skill_dirs": skipped_nested,
        "skipped_links": skipped_links,
        "skipped_junk_files": skipped_junk_files,
        "skipped_sensitive": sorted(skipped_sensitive),
    }
    return files, info


def hash_manifest(files) -> tuple[str, int]:
    h = hashlib.sha256()
    total = 0
    for rel, fp, size in files:
        try:
            fh = sha256_file(fp)
        except OSError:
            continue
        h.update(rel.encode("utf-8"))
        h.update(b"\0")
        h.update(fh.encode("ascii"))
        h.update(b"\n")
        total += size
    return h.hexdigest(), total


def classify_ecosystem(path: str) -> str:
    low = path.lower()
    if "\\appdata\\" in low:
        if "claude" in low:
            return "claude"
        if "openai" in low or "codex" in low:
            return "codex"
        if "antigravity" in low or "gemini" in low:
            return "antigravity"
        if "code" in low and "vscode" in low:
            return "vscode"
        if "chat-on-steroids" in low or "chat on steroids" in low:
            return "chatsteroids"
        if "lmstudio" in low or "lm-studio" in low:
            return "lmstudio"
        if "zcode" in low:
            return "zcode"
        if any(x in low for x in ["\\temp\\", "\\cache\\", "backup", "recovery"]):
            return "backup"
        return "other"
    if "\\.claude\\" in low or low.startswith("c:\\users\\irans\\.claude"):
        return "claude"
    if "\\.codex\\" in low or low.startswith("c:\\users\\irans\\.codex"):
        return "codex"
    if "\\.gemini\\" in low or "antigravity" in low or "\\.antigravity-ide\\" in low:
        return "antigravity"
    if "\\.vscode\\" in low or "\\.copilot\\" in low or "vscode" in low:
        return "vscode"
    if "\\.cc-switch\\" in low:
        return "ccswitch"
    if "lmstudio" in low or "lm-studio" in low:
        return "lmstudio"
    if "\\.zcode\\" in low or "zcode" in low:
        return "zcode"
    if "chat-on-steroids" in low or "chatsteroids" in low:
        return "chatsteroids"
    if any(x in low for x in ["\\.cache\\", "\\cache\\", "\\temp\\", "\\tmp\\", "backup", "recovery", "-work-", "working_copy", "working copy"]):
        return "backup"
    if low.startswith("c:\\users\\irans\\"):
        return "other"
    return "project"


def source_root_label(path: str) -> str:
    parts = Path(path).parts
    if not parts:
        return path
    low = path.lower()
    drive = parts[0] if parts[0].endswith("\\") else parts[0] + "\\"
    rest = parts[1:] if parts[0].endswith("\\") else parts[1:]
    if low.startswith(str(USER_HOME).lower()):
        n = len(USER_HOME.parts)
        # group AppData paths by app (AppData\Local\<App> / AppData\Roaming\<App>)
        if len(parts) > n + 2 and parts[n].lower() == "appdata" and parts[n + 1].lower() in ("local", "roaming"):
            return drive + "\\".join(parts[1:n + 3])
        if len(parts) > n:
            return drive + "\\".join(parts[1:n + 2])  # e.g. .claude\skills
    if len(parts) >= 3 and parts[0].upper().startswith("D:"):
        return drive + "\\".join(parts[1:3])
    if len(parts) >= 2 and parts[0].upper().startswith("F:"):
        return drive + "\\".join(parts[1:2])
    return drive + "\\".join(parts[1:2])


def source_tier(path: str) -> int:
    """Lower is preferred as the canonical copy for identical content."""
    low = path.lower()
    home = str(USER_HOME).lower()
    hsep = home.rstrip("\\")
    def under(rel: str) -> bool:
        return low.startswith(hsep + rel)
    if under("\\.claude\\skills\\"):
        return 0
    if under("\\.codex\\skills\\"):
        return 0
    if under("\\.cc-switch\\skills\\"):
        return 0
    if under("\\.agents\\skills\\"):
        return 0
    if under("\\.gemini\\config\\skills\\"):
        return 0
    if under("\\.copilot\\skills\\"):
        return 0
    if under("\\.lmstudio\\skills\\"):
        return 0
    if under("\\.gemini\\config\\plugins\\"):
        return 1
    if under("\\.claude\\plugins\\marketplaces\\"):
        return 1
    if under("\\.claude\\plugins\\"):
        return 2
    if under("\\.codex\\plugins\\"):
        return 2
    if under("\\.vscode\\"):
        return 2
    if under("\\.copilot\\"):
        return 2
    if under("\\.gemini\\"):
        return 2
    if under("\\.cc-switch\\"):
        return 2
    if under("\\.lmstudio\\"):
        return 2
    if under("\\.zcode\\"):
        return 2
    if under("\\appdata\\"):
        if any(x in low for x in ["\\temp\\", "\\cache\\", "\\backups\\"]):
            return 9
        return 4
    if under("\\"):
        return 3
    if low.startswith("d:\\checksayadi\\") and "\\hando" not in low:
        return 4
    if low.startswith("d:\\checkno-7.7.0-full-source\\"):
        return 4
    if low.startswith("f:\\"):
        return 4
    if low.startswith("d:\\"):
        if any(x in low for x in ["-work-", "working_copy", "working copy", "backup", "recovery", "temp", ".cache", "\\handoff\\"]):
            return 8
        return 5
    return 6


def drive_of(path: str) -> str:
    return Path(path).drive.upper() or "?"


# ---------------------------------------------------------------------------
# Discovery (used by --scan; current run can supply --paths-from files)
# ---------------------------------------------------------------------------

def ripgrep_skill_paths(args: list[str]) -> list[str]:
    rg = shutil.which("rg")
    if not rg:
        return []
    cmd = [rg, "--files", "--hidden", "--no-ignore", "--iglob", "SKILL.md",
           "-g", "!**/node_modules/**", "-g", "!**/.git/**"] + args
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=900)
    except Exception as e:
        print("rg failed:", e)
        return []
    return [ln.strip() for ln in out.stdout.splitlines() if ln.strip()]


def scan_all_drives(extra_roots: list[str]) -> list[str]:
    paths = []
    # user home (everything, including AppData / hidden dirs)
    paths += ripgrep_skill_paths([str(USER_HOME)])
    # other drives
    for drive in "CDEFGHIJKLMNOPQRSTUVWXYZ":
        root = f"{drive}:\\"
        if not os.path.isdir(root):
            continue
        if drive == "C":
            dirs = []
            for entry in os.scandir(root):
                if entry.is_dir(follow_symlinks=False) and entry.name.lower() not in OS_SKIPPED_DIRS and entry.name.lower() != "users":
                    if norm(entry.path) in {norm(x) for x in POLICY_EXCLUDED_ROOTS}:
                        continue
                    dirs.append(entry.path)
            if dirs:
                paths += ripgrep_skill_paths(dirs)
        else:
            dirs = []
            for entry in os.scandir(root):
                if not entry.is_dir(follow_symlinks=False):
                    continue
                if entry.name.startswith("$") or entry.name.lower() == "system volume information":
                    continue
                if any(norm(entry.path) == norm(x) or norm(entry.path).startswith(norm(x) + os.sep) for x in POLICY_EXCLUDED_ROOTS):
                    continue
                dirs.append(entry.path)
            if dirs:
                paths += ripgrep_skill_paths(dirs)
    paths += ripgrep_skill_paths(extra_roots)
    # dedupe case-insensitively
    seen = set()
    out = []
    for p in paths:
        k = norm(p)
        if k not in seen:
            seen.add(k)
            out.append(p)
    return out


def read_path_lists(files: list[str]) -> list[str]:
    paths = []
    for fn in files:
        with open(fn, "r", encoding="utf-8", errors="replace") as f:
            for line in f:
                p = line.strip()
                if p:
                    paths.append(p)
    seen = set()
    out = []
    for p in paths:
        k = norm(p)
        if k not in seen:
            seen.add(k)
            out.append(p)
    return out


# ---------------------------------------------------------------------------
# Main export
# ---------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser(description="Export all Agent Skills from this machine to Desktop\\skills with docs.")
    ap.add_argument("--dest", default=str(DEFAULT_DEST), help="Destination folder (default: Desktop\\skills)")
    ap.add_argument("--paths-from", nargs="*", default=None, help="Optional text files listing SKILL.md paths (skips live scan)")
    ap.add_argument("--extra-root", action="append", default=[], help="Additional root to scan with rg")
    args = ap.parse_args()

    t0 = time.time()
    dest = Path(args.dest)
    if dest.exists() and any(dest.iterdir()):
        print(f"ERROR: destination already exists and is not empty: {dest}")
        sys.exit(2)

    if args.paths_from is not None:
        raw_paths = read_path_lists([p for p in args.paths_from if os.path.exists(p)])
    else:
        raw_paths = scan_all_drives(args.extra_root)

    # policy guard + existence guard
    excluded_norm = [norm(x) for x in POLICY_EXCLUDED_ROOTS]
    paths = []
    skipped_policy = []
    for p in raw_paths:
        np = norm(p)
        if any(np == ex or np.startswith(ex + os.sep) for ex in excluded_norm):
            skipped_policy.append(p)
            continue
        if not os.path.isfile(p):
            continue
        paths.append(p)

    # 1) scan every instance: group cheaply by SKILL.md hash first, then hash
    #    the full payload only once per distinct payload variant.
    print(f"[1/6] Grouping {len(paths)} SKILL.md instances ...")
    by_md: dict[str, dict] = {}
    scan_errors = []
    total_seen_files = 0
    total_seen_bytes = 0
    for idx, skill_md in enumerate(paths, 1):
        folder = os.path.dirname(skill_md)
        try:
            raw_md = Path(skill_md).read_bytes()
        except OSError as e:
            scan_errors.append({"path": skill_md, "error": str(e)})
            continue
        md_sha = hashlib.sha256(raw_md).hexdigest()
        if md_sha not in by_md:
            md_text = raw_md.decode("utf-8", errors="replace")
            name, desc = parse_frontmatter(md_text, os.path.basename(folder))
            by_md[md_sha] = {"md_sha": md_sha, "name": name, "description": desc, "instances": []}
        by_md[md_sha]["instances"].append({
            "source_folder": folder,
            "skill_md_path": skill_md,
            "skill_md_sha256": md_sha,
            "tier": source_tier(skill_md),
        })
        if idx % 2000 == 0:
            print(f"    ... {idx}/{len(paths)} SKILL.md read, {len(by_md)} distinct files ({time.time()-t0:.0f}s)", flush=True)
    print(f"    grouped: {len(paths)} instances -> {len(by_md)} distinct SKILL.md files ({time.time()-t0:.0f}s)")

    by_content: dict[str, dict] = {}
    md_items = list(by_md.items())
    for gi, (md_sha, mg) in enumerate(md_items, 1):
        insts = sorted(mg["instances"], key=lambda x: (x["tier"], len(x["source_folder"]), x["source_folder"].lower()))
        variants = {}
        for inst in insts:
            folder = inst["source_folder"]
            files, info = collect_skill_files(folder)
            size_sum = sum(s for _, _, s in files)
            total_seen_files += len(files)
            total_seen_bytes += size_sum
            sig = tuple((rel, size) for rel, _fp, size in files)
            v = variants.get(sig)
            if v is None:
                ch, payload_bytes = hash_manifest(files)
                v = {
                    "content_sha256": ch,
                    "skill_md_sha256": md_sha,
                    "name": mg["name"],
                    "description": mg["description"],
                    "instances": [],
                    "files": len(files),
                    "bytes": payload_bytes,
                    "skipped_sensitive": sorted(set(info["skipped_sensitive"])),
                }
                variants[sig] = v
                by_content[ch] = v
            inst["content_sha256"] = v["content_sha256"]
            inst["files"] = len(files)
            inst["bytes"] = size_sum
            inst["skipped_sensitive"] = info["skipped_sensitive"]
            inst["skipped_nested_skill_dirs"] = info["skipped_nested_skill_dirs"]
            v["instances"].append(inst)
        if gi % 250 == 0:
            print(f"    ... {gi}/{len(md_items)} payload groups checked, {len(by_content)} unique versions ({time.time()-t0:.0f}s)", flush=True)

    groups = list(by_content.values())
    # choose primary instance per content hash
    for g in groups:
        g["instances"].sort(key=lambda x: (x["tier"], len(x["source_folder"]), x["source_folder"].lower()))
        g["primary"] = g["instances"][0]
    groups.sort(key=lambda g: (g["name"].lower(), g["content_sha256"]))
    print(f"    done: {len(paths)} instances -> {len(groups)} unique skill versions ({time.time()-t0:.0f}s)")

    # 2) assign folder names (slug, variants with hash suffix)
    print("[2/6] Assigning archive folder names...")
    slug_groups = collections.defaultdict(list)
    for g in groups:
        g["slug"] = sanitize_slug(g["name"] or os.path.basename(g["primary"]["source_folder"]))
        slug_groups[g["slug"].casefold()].append(g)

    assigned: dict[str, str] = {}  # casefold folder name -> content hash
    for key, glist in slug_groups.items():
        glist.sort(key=lambda g: (g["primary"]["tier"], len(g["primary"]["source_folder"]), g["primary"]["source_folder"].lower()))
        primary = glist[0]
        base = primary["slug"]
        name = base
        n = 1
        while name.casefold() in assigned:
            n += 1
            name = f"{base}-{n}"
        assigned[name.casefold()] = primary["content_sha256"]
        primary["folder"] = name
        for g in glist[1:]:
            suffix = g["content_sha256"][:10]
            vname = f"{base}--{suffix}"
            n = 1
            while vname.casefold() in assigned:
                n += 1
                vname = f"{base}--{suffix}-{n}"
            assigned[vname.casefold()] = g["content_sha256"]
            g["folder"] = vname

    # fill ecosystem / source labels
    for g in groups:
        p = g["primary"]["source_folder"]
        g["ecosystem"] = classify_ecosystem(p)
        g["ecosystem_label"] = ECOSYSTEM_LABELS[g["ecosystem"]]
        g["primary_source"] = p
        g["primary_skill_md"] = g["primary"]["skill_md_path"]
        g["source_root"] = source_root_label(p)
        g["copies_found"] = len(g["instances"])
        g["drives"] = sorted({drive_of(x["source_folder"]) for x in g["instances"]})
        g["is_variant"] = "--" in g["folder"] and g["folder"].rsplit("--", 1)[1][:10] == g["content_sha256"][:10]

    # 3) copy files
    print(f"[3/6] Copying {len(groups)} skill folders into {dest} ...")
    archive = dest / "skills"
    docs = dest / "docs"
    catalog_dir = dest / "catalog"
    tools_dir = dest / "_tools"
    for d in (archive, docs, catalog_dir, tools_dir):
        d.mkdir(parents=True, exist_ok=True)

    copy_errors = []
    total_files_copied = 0
    total_bytes_copied = 0
    sensitive_files_skipped = []
    for i, g in enumerate(sorted(groups, key=lambda x: x["folder"].lower()), 1):
        src_folder = g["primary"]["source_folder"]
        dst_folder = archive / g["folder"]
        files, info = collect_skill_files(src_folder)
        if info["skipped_sensitive"]:
            sensitive_files_skipped.append({
                "folder": g["folder"],
                "source": src_folder,
                "files": info["skipped_sensitive"],
            })
        try:
            dst_folder.mkdir(parents=True, exist_ok=False)
            for rel, fp, size in files:
                out = dst_folder / rel
                out.parent.mkdir(parents=True, exist_ok=True)
                with open(fp, "rb") as fin, open(out, "wb") as fout:
                    while True:
                        chunk = fin.read(1024 * 1024)
                        if not chunk:
                            break
                        fout.write(chunk)
                total_files_copied += 1
                total_bytes_copied += size
            # verify copied tree hash matches expected
            dfiles, _ = collect_skill_files(str(dst_folder))
            dhash, dbytes = hash_manifest(dfiles)
            if dhash != g["content_sha256"]:
                copy_errors.append({"folder": g["folder"], "error": "content hash mismatch after copy", "source": src_folder})
        except Exception as e:
            copy_errors.append({"folder": g["folder"], "source": src_folder, "error": repr(e)})
        if i % 250 == 0:
            print(f"    ... {i}/{len(groups)} folders copied ({total_bytes_copied/1048576:.1f} MB, {time.time()-t0:.0f}s)", flush=True)
    print(f"    copied {total_files_copied} files, {total_bytes_copied/1048576:.1f} MB, errors={len(copy_errors)} ({time.time()-t0:.0f}s)")

    # 4) catalogs
    print("[4/6] Writing catalog (JSON/CSV) and provenance report...")
    generated_at = dt.datetime.now().astimezone().isoformat(timespec="seconds")

    catalog_items = []
    for g in sorted(groups, key=lambda x: (x["name"].lower(), x["folder"].lower())):
        catalog_items.append({
            "folder": g["folder"],
            "name": g["name"],
            "description": g["description"],
            "skill_md": f"skills/{g['folder']}/SKILL.md",
            "content_sha256": g["content_sha256"],
            "skill_md_sha256": g["skill_md_sha256"],
            "ecosystem": g["ecosystem_label"],
            "source_root": g["source_root"],
            "primary_source": g["primary_source"],
            "copies_found": g["copies_found"],
            "drives_found": g["drives"],
            "files": g["files"],
            "bytes": g["bytes"],
            "is_variant": g["is_variant"],
        })

    with open(catalog_dir / "skills-catalog.json", "w", encoding="utf-8") as f:
        json.dump({
            "generated_at": generated_at,
            "unique_skill_versions": len(catalog_items),
            "unique_skill_names": len({x["name"].lower() for x in catalog_items}),
            "note": "One entry per unique content hash. Variant folder names contain --<hash10>.",
            "skills": catalog_items,
        }, f, ensure_ascii=False, indent=1)

    with open(catalog_dir / "skills-catalog.csv", "w", encoding="utf-8-sig", newline="") as f:
        cols = ["folder", "name", "description", "ecosystem", "source_root", "primary_source",
                "copies_found", "is_variant", "files", "bytes", "content_sha256", "skill_md_sha256"]
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for it in catalog_items:
            w.writerow(it)

    all_instances_report = []
    for g in sorted(groups, key=lambda x: x["folder"].lower()):
        for inst in g["instances"]:
            all_instances_report.append({
                "source_folder": inst["source_folder"],
                "skill_md_path": inst["skill_md_path"],
                "folder": g["folder"],
                "content_sha256": g["content_sha256"],
                "skill_md_sha256": inst["skill_md_sha256"],
                "files": inst["files"],
                "bytes": inst["bytes"],
                "duplicate_collapsed": inst is not g["instances"][0] and inst["source_folder"] != g["primary"]["source_folder"],
            })

    report = {
        "generated_at": generated_at,
        "destination": str(dest),
        "drives_scanned": sorted({drive_of(p) for p in paths}),
        "policy_excluded_roots": POLICY_EXCLUDED_ROOTS,
        "source_skill_md_instances": len(paths),
        "unique_skill_versions": len(groups),
        "unique_skill_names": len({g["name"].lower() for g in groups}),
        "variant_folders": sum(1 for g in groups if g["is_variant"]),
        "files_copied": total_files_copied,
        "bytes_copied": total_bytes_copied,
        "source_instances_scanned_files": total_seen_files,
        "source_instances_scanned_bytes": total_seen_bytes,
        "copy_errors": copy_errors,
        "scan_errors": scan_errors,
        "sensitive_files_skipped": sensitive_files_skipped,
        "source_instances": all_instances_report,
    }
    with open(catalog_dir / "COPY_REPORT.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)

    # 5) docs
    print("[5/6] Writing Persian hand-off documentation...")
    stats = build_stats(groups, paths, total_files_copied, total_bytes_copied, sensitive_files_skipped, copy_errors, scan_errors, dest, generated_at)
    write_docs(dest, groups, catalog_items, stats)

    # 6) tools + self copy
    print("[6/6] Writing helper tools...")
    me = Path(__file__).resolve()
    try:
        shutil.copy2(me, tools_dir / "build_skills_export.py")
    except Exception as e:
        print("could not copy builder:", e)
    write_search_tool(tools_dir)
    write_readme_en(dest, stats)

    print(f"DONE in {time.time()-t0:.0f}s -> {dest}")
    print(f"  unique versions: {len(groups)} | names: {len({g['name'].lower() for g in groups})} | files: {total_files_copied} | size: {total_bytes_copied/1048576:.1f} MB")
    if copy_errors:
        print(f"  COPY ERRORS: {len(copy_errors)}")
    if scan_errors:
        print(f"  SCAN ERRORS: {len(scan_errors)}")


# ---------------------------------------------------------------------------
# Stats + docs
# ---------------------------------------------------------------------------

def build_stats(groups, paths, files_copied, bytes_copied, sensitive_skipped, copy_errors, scan_errors, dest, generated_at):
    eco_unique = collections.Counter(g["ecosystem_label"] for g in groups)
    eco_inst = collections.Counter()
    for g in groups:
        eco_inst[g["ecosystem_label"]] += len(g["instances"])
    roots_inst = collections.Counter(source_root_label(p) for p in paths)
    roots_unique = collections.Counter(g["source_root"] for g in groups)
    drive_inst = collections.Counter(drive_of(p) for p in paths)
    variant_groups = collections.Counter()
    for g in groups:
        if g["is_variant"]:
            variant_groups[g["name"].lower()] += 1
    return {
        "dest": dest,
        "generated_at": generated_at,
        "instances": len(paths),
        "unique": len(groups),
        "unique_names": len({g["name"].lower() for g in groups}),
        "variants": sum(1 for g in groups if g["is_variant"]),
        "variant_name_groups": len(variant_groups),
        "variant_top": variant_groups.most_common(15),
        "files": files_copied,
        "bytes": bytes_copied,
        "mb": round(bytes_copied / 1048576, 1),
        "sensitive_count": sum(len(x["files"]) for x in sensitive_skipped),
        "sensitive_groups": len(sensitive_skipped),
        "sensitive_examples": [(x["folder"], x["files"][:3]) for x in sensitive_skipped[:10]],
        "copy_errors": copy_errors,
        "scan_errors": scan_errors,
        "eco_unique": eco_unique.most_common(),
        "eco_inst": eco_inst.most_common(),
        "roots_inst": roots_inst.most_common(),
        "roots_unique": roots_unique.most_common(),
        "drive_inst": drive_inst.most_common(),
    }


def md_escape_cell(s: str) -> str:
    s = str(s).replace("|", "\\|").replace("\r", " ").replace("\n", " ")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def truncate(s: str, n: int) -> str:
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def pretty_size(nbytes: int) -> str:
    if nbytes >= 1024 ** 3:
        return f"{nbytes / 1024**3:.2f} GB"
    return f"{nbytes / 1024**2:.1f} MB"


def write_docs(dest: Path, groups, catalog_items, st):
    docs = dest / "docs"
    generated_date = st["generated_at"][:10]
    dest_str = str(st["dest"])

    # ---------- CATALOG_FA.md ----------
    lines = []
    lines.append("# کاتالوگ کامل اسکیل‌های آرشیو\n")
    lines.append(f"- تاریخ ساخت: `{generated_date}`")
    lines.append(f"- تعداد نسخه‌های یونیک: **{st['unique']}**")
    lines.append(f"- تعداد نام‌های یونیک: **{st['unique_names']}**")
    lines.append(f"- تعداد نسخه‌های جایگزین/قدیمی (پسوند `--hash`): **{st['variants']}**\n")
    lines.append("> جستجوی سریع‌تر: از فایل `catalog/skills-catalog.csv` در اکسل استفاده کنید یا اجرا کنید: `python _tools\\search_skills.py \"کلیدواژه\"`\n")
    lines.append("| # | پوشه در آرشیو | نام | توضیح (خلاصه) | اکوسیستم | تعداد نسخه یافت‌شده |")
    lines.append("|---:|---|---|---|---|---:|")
    for i, it in enumerate(catalog_items, 1):
        folder_link = f"[`{it['folder']}`](../skills/{it['folder']}/SKILL.md)"
        desc = truncate(md_escape_cell(it["description"]), 170)
        lines.append(f"| {i} | {folder_link} | `{md_escape_cell(it['name'])}` | {desc} | {md_escape_cell(it['ecosystem'])} | {it['copies_found']} |")
    lines.append("")
    (docs / "CATALOG_FA.md").write_text("\n".join(lines), encoding="utf-8")

    # ---------- SOURCES_FA.md ----------
    lines = []
    lines.append("# منابع، آمار و روش کار\n")
    lines.append(f"تاریخ اجرا: `{st['generated_at']}`\n")
    lines.append("## خلاصه اعداد\n")
    lines.append("| مورد | مقدار |")
    lines.append("|---|---:|")
    lines.append(f"| تعداد فایل‌های `SKILL.md` پیدا شده (همه نمونه‌ها) | {st['instances']:,} |")
    lines.append(f"| تعداد نسخه‌های یونیک (بر اساس هش کل پوشه) | {st['unique']:,} |")
    lines.append(f"| تعداد نام‌های یونیک | {st['unique_names']:,} |")
    lines.append(f"| نسخه‌های جایگزین با پسوند هش | {st['variants']:,} |")
    lines.append(f"| تعداد فایل‌های کپی‌شده | {st['files']:,} |")
    lines.append(f"| حجم آرشیو | {pretty_size(st['bytes'])} ({st['bytes']:,} بایت) |")
    lines.append(f"| فایل‌های حساس حذف‌شده (نام‌های ممنوع) | {st['sensitive_count']} |")
    lines.append(f"| خطای کپی | {len(st['copy_errors'])} |")
    lines.append(f"| خطای خواندن/اسکن | {len(st['scan_errors'])} |")
    lines.append("")
    lines.append("## تفکیک بر اساس اکوسیستم (نسخه‌های یونیک)\n")
    lines.append("| اکوسیستم | نسخه یونیک | نمونه‌های یافت‌شده |")
    lines.append("|---|---:|---:|")
    inst_map = dict(st["eco_inst"])
    for label, cnt in st["eco_unique"]:
        lines.append(f"| {label} | {cnt:,} | {inst_map.get(label, 0):,} |")
    lines.append("")
    lines.append("## بیشترین محل‌های پیدا شدن `SKILL.md`\n")
    lines.append("| محل (ریشه) | تعداد نمونه | نسخه یونیک (منبع اصلی) |")
    lines.append("|---|---:|---:|")
    uniq_map = dict(st["roots_unique"])
    for root, cnt in st["roots_inst"][:35]:
        lines.append(f"| `{md_escape_cell(root)}` | {cnt:,} | {uniq_map.get(root, 0):,} |")
    lines.append("")
    lines.append("## درایوهای اسکن‌شده\n")
    lines.append("| درایو | تعداد نمونه |")
    lines.append("|---|---:|")
    for d, c in st["drive_inst"]:
        lines.append(f"| `{d}` | {c:,} |")
    lines.append("")
    lines.append("## نسخه‌های تکراری با نام یکسان\n")
    if st["variant_top"]:
        lines.append("| نام | تعداد نسخه متفاوت |")
        lines.append("|---|---:|")
        for name, c in st["variant_top"]:
            lines.append(f"| `{md_escape_cell(name)}` | {c} |")
        lines.append("")
    lines.append("## روش کار (خلاصه فنی)\n")
    lines.append("1. همه فایل‌های با نام `SKILL.md` (بدون حساسیت به بزرگی/کوچکی حروف) در درایوهای `C`، `D` و `F` جستجو شدند؛ شامل پوشه‌های مخفی، کش‌ها، بکاپ‌ها و پوشه‌های موقت.")
    lines.append("2. برای هر نمونه، کل پوشه اسکیل (شامل `scripts`، `references`، `assets` و...) در نظر گرفته شد؛ به‌جز پوشه‌های اسکیل تودرتو که خودشان جداگانه به‌عنوان اسکیل مستقل ثبت شدند.")
    lines.append("3. هش SHA-256 کل محتوای پوشه (مسیر نسبی + هش هر فایل) محاسبه شد. نمونه‌های با محتوای کاملاً یکسان در یک پوشه ادغام شدند و همه مسیرهای مبدأ در `catalog/COPY_REPORT.json` ثبت شده است.")
    lines.append("4. اگر چند نسخه با نام یکسان ولی محتوای متفاوت وجود داشت، نسخه‌ی اولویت‌دار با نام اصلی و بقیه با پسوند `--<10 کاراکتر هش>` ذخیره شدند.")
    lines.append("5. فایل‌های حساس/اعتبارنامه‌ای (`.env`، `*.pem`، `*.key`، `credentials.json`، `id_rsa` و...) کپی نشدند؛ اما اسکیل‌ها ممکن است حاوی اسکریپت باشند. قبل از اجرا بررسی کنید.")
    lines.append("6. فایل‌های سیستمی/موقت مثل `.git`، `node_modules`، `__pycache__`، `Thumbs.db` و لینک‌ها (symlink/junction) کپی نشدند.")
    lines.append("")
    lines.append("## محدودیت‌ها و استثناها\n")
    lines.append("- طبق سیاست محرمانگی این سیستم، مسیرهای `D:\\Food` و `D:\\Food - Copy` اسکن و کپی **نشدند**.")
    lines.append("- پوشه‌های محافظت‌شده ویندوز (مثل `C:\\Windows`، `$Recycle.Bin`، `System Volume Information`، `Recovery`، `OneDriveTemp`) اسکن نشدند.")
    lines.append("- پروفایل‌های کاربری دیگر (مثل `CodexSandboxOffline`، `CodexSandboxOnline`، `WsiAccount`) به‌دلیل دسترسی‌نداشتن اسکن نشدند؛ در `C:\\Users\\Public` و `Default` اسکیلی پیدا نشد.")
    lines.append("- پوشه‌های `node_modules` و `.git` در جستجو نادیده گرفته شدند.")
    lines.append("- این آرشیو فقط فایل‌های پوشه اسکیل را دارد؛ تنظیمات، اعتبارنامه‌ها، حافظه‌ها یا تاریخچه چت‌ها کپی نشده‌اند.")
    if st["sensitive_count"]:
        lines.append("")
        lines.append("## نمونه فایل‌های حساس کپی‌نشده\n")
        lines.append("| اسکیل | نمونه فایل‌ها |")
        lines.append("|---|---|")
        for folder, fl in st["sensitive_examples"]:
            lines.append(f"| `{folder}` | {md_escape_cell(', '.join(fl))} |")
    lines.append("")
    lines.append("## خطاها\n")
    if not st["copy_errors"] and not st["scan_errors"]:
        lines.append("هیچ خطای کپی یا خواندنی رخ نداد.")
    else:
        if st["scan_errors"]:
            lines.append("### خطاهای اسکن\n")
            for e in st["scan_errors"][:100]:
                lines.append(f"- `{e.get('path')}`: {e.get('error')}")
        if st["copy_errors"]:
            lines.append("### خطاهای کپی\n")
            for e in st["copy_errors"][:100]:
                lines.append(f"- `{e.get('folder')}` از `{e.get('source')}`: {e.get('error')}")
    lines.append("")
    (docs / "SOURCES_FA.md").write_text("\n".join(lines), encoding="utf-8")

    # ---------- INSTALL_FA.md ----------
    install = r"""# راهنمای نصب اسکیل‌ها در ابزارهای مختلف

این فایل را برای همکار/دریافت‌کننده بنویسید. پوشه `skills\<نام اسکیل>` را کامل (نه فقط `SKILL.md`) کپی کنید؛ چون بعضی اسکیل‌ها `scripts/`، `references/` یا `assets/` دارند.

> **نکته مهم درباره نام پوشه:** بعضی ابزارها (مثل VS Code/Copilot و Antigravity) انتظار دارند نام پوشه دقیقاً همان `name` داخل frontmatter فایل `SKILL.md` باشد (حروف کوچک انگلیسی، عدد و خط تیره). اگر اسکیل انتخابی شما پسوند `--hash` دارد، بعد از کپی نام پوشه را به `name` اصلی داخل `SKILL.md` تغییر دهید و نسخه قبلی هم‌نام را غیرفعال/حذف کنید.

## جدول مسیرهای رایج

| ابزار | سطح شخصی (همه پروژه‌ها) | سطح پروژه | توضیح |
|---|---|---|---|
| **Claude Code / Claude CLI** | `%USERPROFILE%\.claude\skills\<skill>` | `<repo>\.claude\skills\<skill>` | پوشه‌های اسکیل در این سیستم هم اینجا بودند |
| **OpenAI Codex (CLI/IDE/App)** | `%USERPROFILE%\.codex\skills\<skill>` و استاندارد باز `%USERPROFILE%\.agents\skills\<skill>` | `<repo>\.agents\skills\<skill>` | Codex در VS Code همچنین `.github\skills` را می‌خواند |
| **Antigravity (App/CLI/IDE) / Gemini** | `%USERPROFILE%\.gemini\config\skills\<skill>` یا `%USERPROFILE%\.agents\skills\<skill>` | `<repo>\.agents\skills\<skill>` (قدیمی: `.agent\skills`) | طبق مستندات Antigravity؛ پلاگین‌ها در `.gemini\config\plugins` بودند |
| **VS Code + GitHub Copilot** | `%USERPROFILE%\.copilot\skills\<skill>` | `<repo>\.github\skills\<skill>` | Copilot همچنین `.claude\skills` و `.agents\skills` را می‌خواند |
| **CC Switch** | `%USERPROFILE%\.cc-switch\skills\<skill>` | — | در این سیستم ۱۳ اسکیل اینجا بود |
| **Chat On Steroids** | `%APPDATA%\chat-on-steroids\skills\<skill>` | — | ۲۶ نمونه در این سیستم دیده شد |
| **LM Studio** | `%USERPROFILE%\.lmstudio\skills\<skill>` | — | در این سیستم پوشه خالی بود؛ اسکیل‌های داخلی bionic در آرشیو هست |
| **Claude Desktop** | مسیر اختصاصی SKILL.md در این سیستم پیدا نشد | — | اگر نسخه شما بخش Skills/Plugins دارد، از همان بخش نصب/وارد کنید یا از Claude Code استفاده کنید |
| **ChatGPT دسکتاپ/موبایل** | اسکیل محلی SKILL.md در این سیستم پیدا نشد | — | فقط فایل‌های runtime در `AppData\Local\OpenAI\Codex\runtimes` دیده شد؛ ChatGPT اسکیل محلی را از این نوع پوشه نمی‌خواند |
| **سایر ابزارها (Cursor/Windsurf/OpenCode و...)** | `<repo>\.agents\skills`، `<repo>\.claude\skills` یا مسیر رسمی همان ابزار | طبق مستندات ابزار | استاندارد Agent Skills در حال فراگیرشدن است؛ مسیر رسمی نسخه خود را چک کنید |

## نمونه دستور نصب (PowerShell)

مثال برای Claude Code:

```powershell
$archive = "C:\Users\irans\OneDrive\Desktop\skills\skills"
$name    = "frontend-design"   # نام پوشه داخل آرشیو
$src     = Join-Path $archive $name
$dstRoot = Join-Path $env:USERPROFILE ".claude\skills"
New-Item -ItemType Directory -Force -Path $dstRoot | Out-Null
Copy-Item -Recurse -Force $src (Join-Path $dstRoot (Split-Path $src -Leaf))
```

برای Codex:

```powershell
$dstRoot = Join-Path $env:USERPROFILE ".codex\skills"
New-Item -ItemType Directory -Force -Path $dstRoot | Out-Null
Copy-Item -Recurse -Force $src (Join-Path $dstRoot (Split-Path $src -Leaf))
```

برای نصب در یک پروژه (مثلاً Copilot):

```powershell
$dstRoot = Join-Path "D:\MyProject" ".github\skills"
New-Item -ItemType Directory -Force -Path $dstRoot | Out-Null
Copy-Item -Recurse -Force $src (Join-Path $dstRoot (Split-Path $src -Leaf))
```

## چک‌لیست بعد از نصب

1. یک چت/سشن **جدید** باز کنید (اسکیل‌ها معمولاً هنگام شروع سشن یا بارگذاری مجدد خوانده می‌شوند).
2. در کادر پیام `/` را تایپ کنید و ببینید نام اسکیل در لیست می‌آید یا نه.
3. اگر ابزار پشتیبانی می‌کند، در صفحه Skills/Customizations وضعیت Active بودن را ببینید.
4. یک درخواست کوچک مرتبط با توضیح اسکیل بدهید و بررسی کنید که دستورالعمل‌های آن اعمال شود.
5. اگر اسکیل دارای `scripts/` است و خطای پایتون/نود گرفت، وابستگی‌های آن را طبق خود اسکیل نصب کنید. برخی اسکیل‌ها عمداً فقط راهنما هستند و اسکریپت اجرا نمی‌کنند.

## فعال‌کردن نسخه‌های جایگزین (`--hash`)

اگر برای یک نام چند نسخه دارید:
- نسخه بدون پسوند = اولویت‌دارترین نسخه کپی‌شده.
- نسخه‌های `name--abcd123456` = نسخه‌های متفاوت (قدیمی/پلاگین/بکاپ/کش‌شده).
- برای استفاده از یک نسخه جایگزین: پوشه فعلی `name` را حذف/تغییرنام دهید و پوشه جایگزین را کپی کنید و نامش را به `name` تغییر دهید.

## امنیت

- فایل‌های حساس (`.env`, `*.pem`, `*.key`, `credentials.json`, ...) کپی نشده‌اند؛ اما ممکن است اسکیل‌ها شامل اسکریپت یا دستورات شل باشند.
- قبل از نصب/اجرای اسکیل از یک منبع ناشناس، `SKILL.md` و پوشه `scripts/` را بخوانید.
- فایل‌های این آرشیو فقط برای مطالعه و استفاده روی سیستم خودتان/تیم است؛ لایسنس هر اسکیل متعلق به سازنده اصلی است.
"""
    (docs / "INSTALL_FA.md").write_text(install, encoding="utf-8")

    # ---------- START_HERE_FA.md ----------
    readme = []
    readme.append("# آرشیو کامل اسکیل‌های سیستم (Agent Skills) — راهنمای شروع\n")
    readme.append(f"تاریخ ساخت: `{generated_date}`  •  محل: `{dest_str}`\n")
    readme.append("این پوشه یک کپی کامل و قابل‌حمل از **همه اسکیل‌های Agent Skills (فایل‌های `SKILL.md`)** است که در این لپ‌تاپ پیدا شده‌اند؛ شامل اسکیل‌های کلود کد، Codex، Antigravity/Gemini، VS Code/Copilot، CC Switch، LM Studio، Chat On Steroids و پوشه‌های پروژه/کش/بکاپ.\n")
    readme.append("## آمار یک‌نگاه\n")
    readme.append("| مورد | مقدار |")
    readme.append("|---|---:|")
    readme.append(f"| نمونه‌های `SKILL.md` پیدا شده در درایوهای C، D، F | **{st['instances']:,}** |")
    readme.append(f"| نسخه‌های یونیک اسکیل (پوشه‌های داخل `skills\\`) | **{st['unique']:,}** |")
    readme.append(f"| نام‌های یونیک اسکیل | **{st['unique_names']:,}** |")
    readme.append(f"| نسخه‌های متفاوت با نام یکسان (پسوند `--hash`) | **{st['variants']:,}** |")
    readme.append(f"| تعداد فایل‌های کپی‌شده | **{st['files']:,}** |")
    readme.append(f"| حجم کل آرشیو | **{pretty_size(st['bytes'])}** |")
    readme.append("")
    readme.append("> پوشه اسکیل‌ها به‌صورت هوشمند بر اساس هش SHA-256 کل محتوا ادغام شده‌اند تا تکراری‌ها حجم اضافه نداشته باشند؛ همه مسیرهای مبدأ در `catalog/COPY_REPORT.json` نگه‌داری شده است.\n")
    readme.append("## ساختار پوشه\n")
    readme.append("```text")
    readme.append("skills/")
    readme.append("├─ START_HERE_FA.md            ← همین فایل (از اینجا شروع کنید)")
    readme.append("├─ README.md                   ← خلاصه انگلیسی")
    readme.append("├─ docs/")
    readme.append("│  ├─ INSTALL_FA.md            ← نصب در Claude Code, Codex, Antigravity, Copilot, ...")
    readme.append("│  ├─ SOURCES_FA.md            ← منابع، آمار، روش کار، محدودیت‌ها")
    readme.append("│  └─ CATALOG_FA.md            ← فهرست کامل همه اسکیل‌ها با لینک به SKILL.md")
    readme.append("├─ catalog/")
    readme.append("│  ├─ skills-catalog.csv       ← فهرست قابل بازکردن در اکسل")
    readme.append("│  ├─ skills-catalog.json      ← فهرست ماشینی")
    readme.append("│  └─ COPY_REPORT.json         ← گزارش کامل منبع هر نسخه + هش‌ها")
    readme.append("├─ _tools/")
    readme.append("│  ├─ search_skills.py         ← جستجوی سریع در کاتالوگ")
    readme.append("│  └─ build_skills_export.py   ← اسکریپت بازسازی آرشیو روی سیستم دیگر")
    readme.append("└─ skills/")
    readme.append("   ├─ <skill-name>/")
    readme.append("   │  ├─ SKILL.md")
    readme.append("   │  └─ ... (scripts / references / assets)")
    readme.append("   └─ <skill-name>--<hash10>/  ← نسخه‌های متفاوت همان نام")
    readme.append("```\n")
    readme.append("## از کجا شروع کنم؟\n")
    readme.append("1. **فایل `docs/INSTALL_FA.md`** را بخوانید تا مسیر نصب هر ابزار را ببینید.")
    readme.append("2. برای پیدا کردن یک اسکیل، در `docs/CATALOG_FA.md` جستجو کنید یا CSV را در اکسل باز کنید، یا در PowerShell اجرا کنید:")
    readme.append("   ```powershell")
    readme.append(f"   cd \"{dest_str}\"")
    readme.append("   python _tools\\search_skills.py \"frontend design\"")
    readme.append("   ```")
    readme.append("3. پوشه اسکیل را **کامل** در مسیر `skills` ابزار خود کپی کنید (مثال‌ها در `docs/INSTALL_FA.md`).")
    readme.append("4. اگر پوشه‌ای پسوند `--hash` دارد، برای نصب آن را به نام اصلی داخل `SKILL.md` تغییرنام دهید.\n")
    readme.append("## نکات مهم\n")
    readme.append(f"- **تکرارها:** از {st['instances']:,} نمونه پیدا شده، فقط محتوای یکتا یک‌بار کپی شده است؛ اگر یک اسکیل در چند پوشه بوده، همه مسیرها در گزارش ثبت شده‌اند.")
    readme.append("- **نسخه‌های قدیمی/متغیر:** اگر نام یک اسکیل چند محتوای متفاوت داشته، نسخه اولویت‌دار با نام ساده و بقیه با پسوند `--<10hex>` آمده‌اند.")
    readme.append("- **امنیت:** فایل‌های حساس مثل `.env`، کلیدها و اعتبارنامه‌ها کپی نشده‌اند؛ با این حال اسکیل‌ها ممکن است اسکریپت داشته باشند. قبل از استفاده از منبع ناشناس، محتوای آن‌ها را بررسی کنید.")
    readme.append("- **استثنای سیاست کاری:** طبق رویه این سیستم، پوشه‌های `D:\\Food` و `D:\\Food - Copy` اسکن نشدند.")
    readme.append("- **محدودیت اسکن:** پوشه‌های محافظت‌شده ویندوز و پروفایل‌های قفل‌شده اسکن نشدند؛ جزئیات در `docs/SOURCES_FA.md` است.")
    readme.append("- **تازگی:** آرشیو در تاریخ `" + generated_date + "` ساخته شده است؛ برای بروزرسانی، اسکریپت `_tools/build_skills_export.py` را روی سیستم مبدأ دوباره اجرا کنید.\n")
    readme.append("## گزارش خطا\n")
    if st["copy_errors"] or st["scan_errors"]:
        readme.append(f"- خطاهای کپی: {len(st['copy_errors'])} — خطاهای اسکن: {len(st['scan_errors'])} (جزئیات در `docs/SOURCES_FA.md` و `catalog/COPY_REPORT.json`).")
    else:
        readme.append("- در زمان ساخت آرشیو هیچ خطای کپی یا خواندنی رخ نداد.")
    readme.append("")
    (dest / "START_HERE_FA.md").write_text("\n".join(readme), encoding="utf-8")
    return 0


def write_readme_en(dest: Path, st):
    text = f"""# Agent Skills Archive ({st['generated_at'][:10]})

This folder is a portable, deduplicated snapshot of all Agent Skills (`SKILL.md` folders) found on the source Windows machine across drives C:, D: and F:.

- Found `SKILL.md` instances: **{st['instances']:,}**
- Unique skill versions: **{st['unique']:,}**
- Unique names: **{st['unique_names']:,}**
- Variant versions (`--hash`): **{st['variants']:,}**
- Files copied: **{st['files']:,}** ({pretty_size(st['bytes'])})

## Start here
- Persian guide: [`START_HERE_FA.md`](START_HERE_FA.md)
- Install per tool: [`docs/INSTALL_FA.md`](docs/INSTALL_FA.md)
- Sources / stats: [`docs/SOURCES_FA.md`](docs/SOURCES_FA.md)
- Full catalog: [`docs/CATALOG_FA.md`](docs/CATALOG_FA.md)
- Spreadsheet catalog: [`catalog/skills-catalog.csv`](catalog/skills-catalog.csv)
- Provenance: [`catalog/COPY_REPORT.json`](catalog/COPY_REPORT.json)

Note: sensitive files (.env, key files, credentials) were excluded, and `D:\\Food` / `D:\\Food - Copy` were excluded per workspace policy. Review skill scripts before running them.
"""
    (dest / "README.md").write_text(text, encoding="utf-8")


def write_search_tool(tools_dir: Path):
    script = r'''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Quick search in the archive catalog: python search_skills.py "keywords" """
import json, pathlib, sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = pathlib.Path(__file__).resolve().parent.parent
CAT = ROOT / "catalog" / "skills-catalog.json"

def main():
    if len(sys.argv) < 2:
        print('Usage: python search_skills.py "keywords"')
        return
    terms = [t.lower() for t in " ".join(sys.argv[1:]).split() if t.strip()]
    data = json.loads(CAT.read_text(encoding="utf-8"))
    scored = []
    for it in data["skills"]:
        name = it["name"].lower(); desc = it["description"].lower(); folder = it["folder"].lower()
        score = 0
        for t in terms:
            if t == name: score += 20
            elif t in name: score += 8
            if t in folder: score += 4
            if t in desc: score += 2
        if score:
            scored.append((score, it))
    scored.sort(key=lambda x: (-x[0], x[1]["name"].lower()))
    if not scored:
        print("No match.")
        return
    for score, it in scored[:25]:
        print(f"[{score}] {it['name']}  ->  skills/{it['folder']}")
        print(f"     {it['description'][:180]}")
        print(f"     copies={it['copies_found']}  ecosystem={it['ecosystem']}")

if __name__ == "__main__":
    main()
'''
    (tools_dir / "search_skills.py").write_text(script, encoding="utf-8")


if __name__ == "__main__":
    main()
