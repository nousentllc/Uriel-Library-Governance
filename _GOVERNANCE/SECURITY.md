# Security

ULG is an inspectable governance specification, not a hardened security boundary. Natural-language control/data separation can reduce accidental instruction confusion but cannot guarantee resistance to prompt injection, memory poisoning, data exfiltration, or hostile tools.

Do not place secrets in a corpus solely because ULG is installed. Use platform access controls, least privilege, deterministic validation, principal-scoped retrieval, and isolated execution where consequences are material.

## Reporting

Report security concerns to the repository or distribution channel from which this package was obtained. Do not include private corpus contents in a public report.
