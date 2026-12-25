# Dependencies and Supply Chain

Inventory actual JS/Python manifests and lockfiles. Check unmaintained or vulnerable versions, transitive dependency risk, typosquatting/confusion, install scripts, actions pinning, container bases, license restrictions and sensitive CI credentials. Favor reproducible pinned lockfiles and minimal permission scopes.

When installed, use `npm audit`, `pip-audit`, OSV, Gitleaks/Trivy/CodeQL appropriately; account for scanners that transmit package metadata or source. Do not run remote scanners without authorization or quietly upgrade major versions. Give advisory ID, affected version, exploitability context, compatible patch path, breaking risk and verification status.

The local dependency helper lists manifest evidence and only runs local opt-in scanners when explicitly requested; its default output is not proof of no vulnerabilities.
