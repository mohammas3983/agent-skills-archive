"""Publish factual task events to the local JARVIS status window (stdlib only)."""
import argparse
import json
import os
from pathlib import Path
import tempfile
import time


def publish(project, **changes):
    folder = Path(project).resolve() / '.jarvis'
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / 'live-status.json'
    previous = {}
    if target.exists():
        previous = json.loads(target.read_text(encoding='utf-8-sig'))
    previous.update(changes)
    previous.update(schema_version=1, updated_at=time.time(),
                    sequence=previous.get('sequence', 0) + 1,
                    project=str(Path(project).resolve()))
    fd, temporary = tempfile.mkstemp(prefix='status-', suffix='.tmp', dir=folder)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as stream:
            json.dump(previous, stream, ensure_ascii=False, indent=2, allow_nan=False)
        os.replace(temporary, target)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)
    return previous


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', required=True)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--event', help='JSON object of actual state changes')
    group.add_argument('--event-file', help='UTF-8 JSON file of actual state changes')
    args = parser.parse_args()
    event = json.loads(Path(args.event_file).read_text(encoding='utf-8-sig') if args.event_file else args.event)
    if not isinstance(event, dict):
        parser.error('--event must be a JSON object')
    result = publish(args.project, **event)
    print(json.dumps({'sequence': result['sequence'], 'updated_at': result['updated_at']}))


if __name__ == '__main__':
    main()
