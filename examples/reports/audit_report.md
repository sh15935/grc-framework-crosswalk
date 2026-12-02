# GRC Gap Analysis Report

Educational assessment — not legal compliance certification.

- **Organization:** Northbridge Services (fictional)
- **Assessment scope:** Illustrative sample: identity, IT operations, governance and selected supporting controls; 25 of 100 controls assessed
- **Assessor:** Simulated assessment – portfolio demonstration
- **Assessment date:** 2026-12-02

## Executive summary

- Controls: 100
- Evaluated: 25
- Implementation score: 66.0%
- Assessment coverage: 25.0%
- Identified gaps: 12
- Data quality warnings: 0

- Compliant: 13
- Partially compliant: 7
- Non-compliant: 5
- Not assessed: 75
- Not applicable: 0

Scores: compliant = 1, partial = 0.5, non-compliant = 0. Not assessed and not applicable are excluded from the score. Coverage is evaluated / (total - not applicable).

## Results by domain

| Domain | Evaluated | Applicable | Score | Coverage | Gaps |
|---|---:|---:|---:|---:|---:|
| Authentication and Secure Communications | 2 | 7 | 50.0% | 28.6% | 1 |
| Business Continuity and Recovery | 3 | 10 | 50.0% | 30.0% | 2 |
| Control Effectiveness | 1 | 8 | 50.0% | 12.5% | 1 |
| Cryptography | 1 | 7 | 100.0% | 14.3% | 0 |
| Cyber Hygiene and Training | 1 | 8 | 100.0% | 12.5% | 0 |
| HR, Access and Asset Management | 5 | 15 | 50.0% | 33.3% | 3 |
| Incident Management | 3 | 10 | 50.0% | 30.0% | 2 |
| Risk Management and Governance | 4 | 10 | 87.5% | 40.0% | 1 |
| Secure Development and Vulnerabilities | 3 | 15 | 83.3% | 20.0% | 1 |
| Supply Chain Security | 2 | 10 | 75.0% | 20.0% | 1 |

## Prioritized remediation plan

Ordered by catalog criticality, then non-compliant before partial. Validate priorities with actual business impact and likelihood.

| ID | Control | Criticality | Status | Finding | Action | Owner | Deadline |
|---|---|---|---|---|---|---|---|
| AUTH-001 | MFA for privileged access | High | Non-compliant | Two privileged cloud accounts do not enforce MFA. | Enforce MFA on privileged accounts and review exceptions. | IAM Lead | 2026-12-16 |
| BCM-005 | Restore testing | High | Non-compliant | Backup jobs succeed but no restoration test is recorded. | Test restoration of critical systems against recovery objectives. | IT Operations | 2026-12-16 |
| IAM-002 | Account deprovisioning | High | Non-compliant | Two of ten sampled departed staff retained enabled accounts. | Disable orphaned accounts and automate HR termination notifications. | IAM Lead | 2026-12-16 |
| IAM-003 | Periodic access review | High | Non-compliant | No periodic access review records; system owners confirm reviews not performed. | Run owner-led access reviews and track revoked entitlements. | IAM Lead | 2026-12-16 |
| INC-010 | Response exercises | High | Non-compliant | No incident response exercise records available; team confirms none performed. | Conduct a ransomware tabletop exercise and track lessons. | Security Lead | 2026-12-16 |
| BCM-004 | Backup isolation | High | Partially compliant | One backup copy is isolated; administrative access is shared with production. | Separate backup administration and validate isolation. | IT Operations | 2027-01-15 |
| EFF-003 | Corrective action tracking | High | Partially compliant | Corrective actions have owners but some have no due dates. | Set target dates and review overdue actions monthly. | GRC Lead | 2027-01-15 |
| IAM-004 | Privileged access inventory | High | Partially compliant | Domain admins inventoried; cloud privileged roles excluded. | Consolidate on-premises and cloud privileged account inventories. | IAM Lead | 2027-01-15 |
| INC-004 | Central security logging | High | Partially compliant | Domain controllers send logs; cloud identity logs are not collected. | Enable cloud identity logging and test ingestion. | SOC Lead | 2027-01-15 |
| RISK-003 | Risk register | High | Partially compliant | Risk register exists but cloud supplier risks are missing. | Add cloud supplier risk scenarios and assign owners. | GRC Lead | 2027-01-15 |
| SUP-003 | Supplier due diligence | High | Partially compliant | Only two of five sampled critical suppliers have security assessments. | Assess outstanding suppliers and document risk decisions. | Procurement | 2027-01-15 |
| VUL-003 | Patch prioritization | High | Partially compliant | Patch deadlines exist but overdue high-severity findings lack escalation. | Introduce escalation for overdue high-severity patches. | IT Operations | 2027-01-15 |

## Data quality warnings

No missing evidence references or exclusion justifications detected by these basic checks.

## Limitations

Results are based on assessor-entered statuses, not automated testing of evidence. Framework mappings are indicative and require individual validation. Scores are unweighted implementation indicators, not legal compliance or risk acceptance decisions.
