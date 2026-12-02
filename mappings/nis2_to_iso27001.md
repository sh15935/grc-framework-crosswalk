
# NIS2 Cybersecurity Framework Crosswalk

## Objective

This mapping identifies relationships between NIS2 Article 21(2)
and selected security controls from:

- ISO/IEC 27001:2022
- ANSSI Cyber Hygiene Guide (2017)
- NIST Cybersecurity Framework 2.0

## Controls Mapping

| NIS2 Art. 21(2) | Measure | ISO 27001:2022 | ANSSI | NIST CSF 2.0 |
|---|---|---|---|---|
| (a) | Risk analysis and security policies | 5.2, 6.1.2, 6.1.3, 8.2, 8.3, A.5.1 | 41 | GV.RM, GV.PO, ID.RA |
| (b) | Incident handling | A.5.24–A.5.28, A.6.8, A.8.16 | 36, 39, 40 | DE.CM, DE.AE, RS.MA, RS.AN, RS.CO, RS.MI |
| (c) | Business continuity, backup and crisis management | A.5.29, A.5.30, A.8.13, A.8.14 | 37, 40 (partial) | PR.IR, PR.DS, RC.RP, RC.CO |
| (d) | Supply chain security | A.5.19–A.5.23 | 3, 25, 42 (partial) | GV.SC |
| (e) | Secure acquisition, development, maintenance and vulnerability disclosure | A.8.8, A.8.9, A.8.25–A.8.32 | 14, 34, 35, 38 (partial) | ID.RA, PR.PS, GV.SC |
| (f) | Assessment of security measure effectiveness | 9.1, 9.2, 9.3, A.5.35, A.5.36 | 38 | GV.OV, ID.IM |
| (g) | Cyber hygiene and security training | 7.2, 7.3, A.6.3, A.8.7, A.8.9 | 1, 2, 14, 34 | PR.AT, PR.PS |
| (h) | Cryptography and encryption | A.8.24 | 18, 21, 31 | PR.DS |
| (i) | HR security, access control and asset management | A.5.9–A.5.11, A.5.15–A.5.18, A.6.1–A.6.6, A.8.2, A.8.3 | 4–12, 29 (partial) | GV.RR, ID.AM, PR.AA |
| (j) | MFA, continuous authentication and secure communications | A.5.14, A.5.17, A.8.5, A.8.24 | 13, 18, 21, 24, 32 (partial) | PR.AA, PR.DS, PR.IR, RS.CO |

## Audit Evidence Examples

| Requirement | Expected evidence |
|---|---|
| NIS2-21a | Risk register, approved security policy, risk treatment plan |
| NIS2-21b | Incident response plan, incident tickets, security logs |
| NIS2-21c | Backup policy, restoration test results, BCP and DRP |
| NIS2-21d | Supplier inventory, security clauses, supplier assessments |
| NIS2-21e | Vulnerability reports, patch records, secure development procedures |
| NIS2-21f | Internal audit reports, security KPIs, corrective action plans |
| NIS2-21g | Training records, awareness campaigns, security configurations |
| NIS2-21h | Encryption policy, key management procedures, TLS configurations |
| NIS2-21i | Asset inventory, access reviews, onboarding and offboarding records |
| NIS2-21j | MFA configurations, authentication logs, secure communication procedures |

## Mapping Methodology

1. Identify the NIS2 cybersecurity requirement.
2. Identify related ISO 27001 clauses and Annex A controls.
3. Identify supporting ANSSI cyber hygiene measures.
4. Map relevant NIST CSF 2.0 categories.
5. Define examples of evidence to collect during an assessment.
6. Validate applicability and effectiveness within the audit scope.

## Limitations

This is an independent educational crosswalk.

Mappings are indicative, selective and may provide only
partial coverage of individual requirements.

The ANSSI references refer to the 2017 Cyber Hygiene Guide,
not the French ReCyF framework.

ISO references beginning with A refer to Annex A controls.
Other ISO references refer to management system clauses.

NIST references are at the category level.

This mapping does not constitute certification, legal advice,
or proof of regulatory compliance.

## References

- [NIS2 Directive (EU) 2022/2555](https://eur-lex.europa.eu/eli/dir/2022/2555/oj)
- [ISO/IEC 27001:2022](https://www.iso.org/standard/27001)
- [ANSSI Cyber Hygiene Guide](https://messervices.cyber.gouv.fr/guides/guide-dhygiene-informatique)
- [NIST CSF 2.0](https://doi.org/10.6028/NIST.CSWP.29)
- [BSI NIS2 to ISO 27001 Mapping Tool](https://www.bsigroup.com/globalassets/localfiles/nl-nl/iso-iec-27001/resources/bsi-ce-nis2-mapping-tool-25-en-nl.pdf)
- [ENISA NIS2 Technical Implementation Guidance](https://www.enisa.europa.eu/publications/nis2-technical-implementation-guidance)

## Author

Safae Sahih
Cybersecurity Engineering Student - ENSA Tangier
