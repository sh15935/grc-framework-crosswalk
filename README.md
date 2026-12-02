# GRC Framework Crosswalk & Gap Analysis Toolkit

A Python and Excel toolkit for conducting structured cybersecurity control assessments, mapping security frameworks, identifying implementation gaps, and generating prioritized remediation plans.

Developed as an independent educational portfolio project for IT audit, cyber risk management, governance, risk and compliance (GRC), and identity and access management (IAM).

## Features

- 100 proposed auditable controls organized into 10 security domains.
- Indicative crosswalk between NIS2 Article 21(2), ISO/IEC 27001:2022, the ANSSI Cyber Hygiene Guide (2017), and NIST CSF 2.0.
- Control catalog with objectives, audit questions, procedures, evidence examples, risks, and remediation guidance.
- Excel assessment workbook with status dropdowns, an assessment dashboard, and corrective action tracking.
- Python engine that validates control identifiers and assessment statuses, calculates implementation scores and coverage, and identifies gaps.
- Markdown audit report and CSV remediation plan, ordered by catalog criticality and implementation status.
- Basic warnings for missing evidence references and missing exclusion justifications.

## Workflow

```mermaid
flowchart TD
    A[Cross-framework control catalog] --> B[Excel assessment workbook]
    B --> C[Assessor records evidence and statuses]
    A --> D[Python gap analysis engine]
    C --> D
    D --> E[Audit report]
    D --> F[Prioritized remediation plan]
```

## Repository structure

```text
grc-framework-crosswalk/
├── data/controls_mapping.csv
├── mappings/nis2_to_iso27001.md
├── templates/compliance_assessment.xlsx
├── src/gap_analysis.py
├── examples/
│   ├── demo_assessment.xlsx
│   └── reports/
│       ├── audit_report.md
│       └── remediation_plan.csv
├── tests/test_gap_analysis.py
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Quick start

Prerequisites: Python 3.10+ and a spreadsheet editor that supports XLSX files.

```bash
git clone https://github.com/sh15935/grc-framework-crosswalk.git
cd grc-framework-crosswalk
python -m pip install -r requirements.txt
```

Run the demonstration:

```bash
python src/gap_analysis.py --assessment examples/demo_assessment.xlsx --output examples/reports
```

Open the [sample audit report](examples/reports/audit_report.md) and [remediation plan](examples/reports/remediation_plan.csv).

To conduct a new assessment, make a local copy of `templates/compliance_assessment.xlsx` (for example, `my_assessment.xlsx`). Fill in the assessment metadata and record statuses, evidence references, findings, corrective actions, owners, and deadlines in the Assessment worksheet. Do not change the control IDs or column headers.

```bash
python src/gap_analysis.py --assessment my_assessment.xlsx --output reports
```

## Scoring methodology

| Status | Implementation score |
|---|---:|
| Compliant | 1.0 |
| Partially compliant | 0.5 |
| Non-compliant | 0.0 |
| Not assessed | Excluded |
| Not applicable | Excluded (justify in findings) |

Implementation score = sum of scores / number of evaluated controls.

Assessment coverage = evaluated controls / (total controls minus not applicable controls).

An empty assessment produces an implementation score of N/A. Both partial and non-compliant statuses are counted as gaps. Remediation is sorted by catalog criticality, then by full gaps before partial gaps. This is a prioritization heuristic, not a formal residual risk calculation.

## Demonstration: Northbridge Services

Northbridge Services is a fictional organization. The example contains simulated evidence references and findings, not client data.

| Metric | Result |
|---|---:|
| Total controls | 100 |
| Evaluated controls | 25 |
| Compliant | 13 |
| Partially compliant | 7 |
| Non-compliant | 5 |
| Not assessed | 75 |
| Implementation score | 66.0% |
| Assessment coverage | 25.0% |
| Identified gaps | 12 |
| Data quality warnings | 0 |

Example findings include missing MFA on privileged accounts, delayed account deprovisioning, absent periodic access reviews, and untested backup restoration. The 66% score describes only the evaluated sample; it does not establish organization-wide compliance.

## Testing

```bash
python -m unittest discover -s tests -v
```

Tests cover the blank assessment, the simulated assessment, scoring with excluded controls, and mismatched control identifiers.

## Limitations and responsible use

- The 100 controls are an educational decomposition, not an official NIS2 control catalog.
- The framework mappings are selective and indicative, not formally validated equivalences. Check original sources and applicable national legislation for real engagements.
- The engine processes assessor-entered statuses. It does not independently verify technical controls or authenticate audit evidence.
- Scores are unweighted implementation indicators, not legal compliance certification or risk acceptance decisions.
- Keep actual assessment workbooks, sensitive evidence, and client reports outside the public repository. Publish only fictional, anonymized, or authorized material.

## References

- [NIS2 Directive (EU) 2022/2555](https://eur-lex.europa.eu/eli/dir/2022/2555/oj)
- [ISO/IEC 27001](https://www.iso.org/standard/27001)
- [ANSSI Cyber Hygiene Guide](https://messervices.cyber.gouv.fr/guides/guide-dhygiene-informatique)
- [NIST Cybersecurity Framework 2.0](https://doi.org/10.6028/NIST.CSWP.29)

## Author

**Safae Sahih** — Cybersecurity and Cyberintelligence Engineering Student, ENSA Tangier.

[LinkedIn](https://www.linkedin.com/in/safae-sahih-b31228270/)

## License

MIT — see [LICENSE](LICENSE). External standards and regulatory materials remain subject to their respective terms.
