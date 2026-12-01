# Security Policy

`anti-generic-ux` takes the security, reliability, and predictability of AI agent workflows seriously. As a tool designed to guide interface architecture and audit frontend codebases, ensuring zero malicious prompt injection, zero path traversal, and zero secret leakage is paramount.

---

## Supported Versions

Security updates are maintained for the following versions:

| Version | Supported | Notes |
| :--- | :--- | :--- |
| `1.0.x` (main) | :white_check_mark: | Active release branch |
| `< 1.0` | :x: | Unsupported prototype snapshots |

---

## Reporting a Vulnerability

If you discover a security vulnerability, prompt injection vector, or unexpected behavior within `anti-generic-ux`:

**Please DO NOT open a public GitHub issue.** Public issues disclose vulnerabilities before a patch can be deployed.

Instead, report security concerns via:
1. **GitHub Private Vulnerability Reporting:** Navigate to the **Security** tab of the repository and select **Report a vulnerability**.
2. **Security Contact:** Email security concerns directly to `maintainers@agent-skills.org`.

### What to Include in Your Report

To help us triage and resolve the issue quickly, please provide:
- Description of the vulnerability or security flaw.
- Step-by-step instructions or minimal reproducible test case.
- Potential impact on the host system or agent runtime.
- Affected environment, Python version, OS, and agent harness.
- Proposed fix or mitigation, if available.

### Response Timelines

- **Initial Acknowledgment:** Within 48 hours of report submission.
- **Triage & Assessment:** Within 5 business days.
- **Patch Release:** Coordinated with the reporter before public disclosure.

---

## Security Architecture & Threat Model

`anti-generic-ux` operates under strict security boundaries:
1. **Zero External Dependencies:** `audit_ui_slop.py` relies exclusively on the Python standard library, eliminating third-party supply chain risks and pip dependency attacks.
2. **Read-Only Audits:** Static analysis inspects files with standard file reads without executing arbitrary external code.
3. **No Network Telemetry:** Transmits zero analytics or external tracking data.
4. **Zero Secrets Exposure:** Audits do not log credentials, tokens, or environment files.
