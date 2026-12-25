---
name: codex-deliva-seo
description: "Audit, implement and verify DELIVA technical SEO, server-rendered public content, metadata, links, mobile performance and Google Search Console. Use for DELIVA Google visibility and index readiness while preserving private role panels."
disable-model-invocation: true
---

## Imported skill compatibility

This is a local reference imported from another assistant's skill library.
Applicable system instructions, the user's authorization, and the current project's
rules take priority. Installation does not authorize commands, network requests,
deployment, production changes, or access to other projects. Paths, logging rules,
providers, and deployment targets belonging to DELIVA/Food apply only in that project.
Check actual tool availability before following assistant-specific examples. Do not
invent missing tools or bypass host approval/security controls. Report unavailable
integrations rather than claiming the workflow was executed.

# DELIVA SEO

Native Codex workflow inspired by Claude SEO, adapted to DELIVA's Next.js frontend, Persian audience and private panels. Preserve the user's selected manager/provider and worker policy. Claude, paid SEO integrations and upstream installers are not required.

## Inspect and measure

Read workspace AGENTS, current shared state/authorization and current deployment. Identify public routes, exact live frontend artifact and overlapping claims. Preserve unrelated dirty changes. Keep AI_SHARED intent/outcome records and a concise own handoff. Local code, successful build, deployed artifact and Google's index are separate evidence levels.

Use an available Python interpreter to run scripts/audit_site.py --help, then --base-url https://delivafood.ir --output <absolute-json-path> --max-pages 12. The script uses only the standard library. Review its findings, not just exit status. Fetch bounded public pages without cookies, credentials or external crawling. Raw HTTP checks do not prove rendered schema absence or Core Web Vitals. Compare rendered DOM and JS-disabled content with actual browser tools.

## Implement useful fixes

- Index substantial public pages explicitly. Keep authentication, account/role panels, drafts, labs, search states and unfinished legal pages noindex and outside the sitemap. Let Google read noindex; robots is not access control. Keep required Next assets crawlable. Check both robots meta and X-Robots-Tag.
- Use the real HTTPS apex independent of incoming Host. Self-canonical unique content and consolidate actual duplicates with permanent redirects preserving path/query. Never inherit a homepage canonical on every route. Verify real 404, www/HTTP and slash behavior on the serving edge. Google accepts 301/308; follow the owner's requested code when feasible.
- Inspect main text in served HTML with scripts/styles removed, and in a JS-disabled browser. Client components can be server rendered. Check meaningful CMS raw/rendered differences. Keep content accessible without motion or interaction. Fix internal page/fragment links; merge thin duplicates only when equivalent content exists, otherwise exclude them.
- Give actual pages accurate distinct titles/descriptions, one visible primary H1, ordered headings, descriptive anchors and useful alt text. Empty alt is correct for decorative imagery. Distinguish hidden loading/404 templates in streamed HTML from visible duplicate headings. Remove unsolicited obstructive marketing overlays; preserve user-triggered functional/authentication dialogs.
- Server-render factual Organization/WebSite JSON-LD. Article/Product applies only to genuine matching public pages. Do not fabricate prices, availability, affiliation, reviews, ratings or FAQ rich-result promises. Safely escape less-than characters in serialization. Syntax validity is not Google eligibility.
- Measure routes and asset costs before optimization. Identify three slowest measured routes; compare under the same viewport/network/cache method. Split unused JS while retaining SSR of primary text; prioritize real LCP assets, lazy-load below-fold media and preserve responsive sizes. Never cache personalized responses publicly. Emulation and lab samples are not handset evidence, field p75 CWV or proven ranking gains.

Use [acceptance checks](references/acceptance.md) for the owner's full request. Use [research and keyword notes](references/research.md) for provenance and service constraints. Consult Google's current official sources for changeable eligibility rules.

## Search Console and publication

Use the owner's authenticated browser, exact property and real HTML/file/DNS verification token. Do not invent tokens or substitute accounts. Verification material is intended to be public; browser sessions and credentials are private. Retain the verification artifact after success.

Build a narrow reversible release from the current deployed source. Verify exact artifact, canary, health and rollback while preserving backend/OTP/mail work. Do not ship unrelated dirty files. After publication verify the served tag, confirm ownership through Google's UI, submit the valid sitemap and request the intended canonical URL. Report actual UI outcomes: pending tests, quotas or a request receipt do not establish indexing. Request owner input only for real missing access or decisions. No paid APIs, bought backlinks, unsolicited schedules or ranking/revenue guarantees.

## Deliver evidence

Report changed files/artifact; passed, failed and unrun checks; index-ready URLs; excluded pages; actual verification/submission/index-request status; owner-dependent content or access; and links to durable reports. Label keyword hypotheses when volume/competition/conversion data is absent. Analyze actual Search Console queries and conversions when available; do not claim analytics connection or ranking improvement from technical fixes alone.
