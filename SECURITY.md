# Security policy

## Status
This is a prototype that targets **Stellar Testnet only**. Never use it with real funds. No security audit has been performed or is claimed.

## Reporting a vulnerability
**Do not report vulnerabilities in public issues, discussions or pull requests.**

Use GitHub Private Vulnerability Reporting for this repository: open the "Security" tab and choose "Report a vulnerability". If that option is not available, open a public issue titled "Security contact request" that contains **no** vulnerability details, and the maintainer will arrange a private channel.

Include the affected files or commit, the impact, and reproduction steps. Do not include secrets or personal data.

## Scope
- In scope: code and CI configuration in this repository.
- Out of scope: third-party dependencies (report those upstream), Stellar network infrastructure, and anything on mainnet.

## Handling secrets
Never commit keys, seeds, tokens or `.env` files. CI runs Gitleaks over the full Git history. A clean scan does not prove that no sensitive data is present. If a credential is ever exposed, rotate it immediately, because removing it from the repository does not remove it from history.
