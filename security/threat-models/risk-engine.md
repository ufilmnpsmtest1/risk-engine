# Threat Model: Contoso Risk Engine

**Methodology:** STRIDE per element · **Version:** 1 · **Owner:** Product security, Contoso Global
**Reviewed:** 5 November 2026 · **Next review:** May 2027

## System

A FastAPI service the Payments API calls to score each payment instruction. Scoring rules are loaded from a YAML file shipped with the service; a sanctions list service is called for large payments.

## Threats and mitigations

| ID | Element | STRIDE | Threat | Mitigation | Status |
| --- | --- | --- | --- | --- | --- |
| R1 | Score endpoint | Spoofing | A caller other than the Payments API asks for scores | mTLS between the Payments API and the engine | Mitigated |
| R2 | Rules file | Tampering | Rules changed to let fraud through | Rules shipped in the signed image, changes reviewed | Mitigated |
| R3 | YAML loading | Elevation of privilege | Code execution through PyYAML 5.3.1's full loader (CVE-2020-14343) | Rules file is not user input | **Open**: switch to safe_load and update PyYAML |
| R4 | Sanctions call | Denial of service | Slow sanctions service blocks scoring | 5-second timeout, fail to manual review | Mitigated |
| R5 | Logs | Information disclosure | Payer names in logs | Names hashed in logs | Mitigated |
