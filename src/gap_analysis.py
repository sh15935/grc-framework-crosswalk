"""Educational GRC gap analysis engine; run from any working directory."""
from __future__ import annotations

import argparse
import csv
from collections import Counter
from pathlib import Path
from datetime import date, datetime

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
SCORES = {"Compliant": 1.0, "Partially compliant": 0.5, "Non-compliant": 0.0}
STATUSES = (*SCORES, "Not assessed", "Not applicable")
SEVERITY = {"Critical": 4, "High": 3, "Medium": 2, "Low": 1}
ASSESSMENT_FIELDS = ("control_id", "status", "evidence_reference", "findings", "corrective_action", "action_owner", "target_date")
CATALOG_FIELDS = ("control_id", "domain", "control_name", "criticality", "nis2_article", "iso27001", "anssi", "nist_csf", "remediation", "expected_evidence", "risk_description")


def clean(value):
    if value is None:
        return ""
    if isinstance(value, datetime):
        return value.date().isoformat()
    if isinstance(value, date):
        return value.isoformat()
    return str(value).strip()


def unique_rows(rows, label):
    indexed = {}
    for row in rows:
        key = row.get("control_id", "")
        if not key or key in indexed:
            raise ValueError(f"Missing or duplicate control_id in {label}: {key!r}")
        indexed[key] = row
    return indexed


def read_catalog(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        missing = set(CATALOG_FIELDS) - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Missing catalog columns: {sorted(missing)}")
        rows = unique_rows(({k: clean(v) for k, v in r.items()} for r in reader), "catalog")
    if not rows:
        raise ValueError("Catalog is empty")
    for key, row in rows.items():
        if row["criticality"] not in SEVERITY:
            raise ValueError(f"Invalid criticality for {key}: {row['criticality']}")
    return rows


def read_assessment(path):
    wb = load_workbook(path, read_only=True, data_only=True)
    try:
        sheet = wb["Assessment"]
        rows = iter(sheet.values)
        headers = [clean(v) for v in next(rows, ())]
        missing = set(ASSESSMENT_FIELDS) - set(headers)
        if missing:
            raise ValueError(f"Missing assessment columns: {sorted(missing)}")
        result = unique_rows((dict(zip(headers, map(clean, r))) for r in rows if any(v is not None and v != "" for v in r)), "assessment")
        for key, row in result.items():
            row["status"] = row["status"] or "Not assessed"
            if row["status"] not in STATUSES:
                raise ValueError(f"Invalid status for {key}: {row['status']!r}")
        metadata = {}
        if "Start Here" in wb.sheetnames:
            for row in wb["Start Here"].iter_rows(min_row=4, max_row=7, max_col=2, values_only=True):
                metadata[clean(row[0])] = clean(row[1])
        return result, metadata
    finally:
        wb.close()


def metrics(rows):
    counts = Counter(r["status"] for r in rows)
    total = len(rows)
    evaluated = sum(counts[s] for s in SCORES)
    applicable = total - counts["Not applicable"]
    score = sum(counts[s] * v for s, v in SCORES.items()) / evaluated if evaluated else None
    coverage = evaluated / applicable if applicable else None
    return counts, evaluated, score, coverage


def pct(value):
    return "N/A" if value is None else f"{value:.1%}"


def priority(row):
    # Heuristic: criticality first, then full gaps before partial gaps.
    # This is not a formal risk assessment or residual risk score.
    return SEVERITY[row["criticality"]], row["status"] == "Non-compliant"


def md(value):
    return clean(value).replace("\\", "\\\\").replace("|", "\\|").replace("\r", " ").replace("\n", " ").replace("<", "&lt;").replace(">", "&gt;") or "—"


def safe_csv(value):
    value = clean(value)
    return "'" + value if value.startswith(("=", "+", "-", "@", "\t", "\r")) else value


def generate(catalog, assessment, metadata, output):
    if catalog.keys() != assessment.keys():
        raise ValueError(f"Control IDs do not match. Missing: {sorted(catalog.keys() - assessment.keys())}; unexpected: {sorted(assessment.keys() - catalog.keys())}")
    rows = [{**c, **{k: assessment[key].get(k, "") for k in ASSESSMENT_FIELDS if k != "control_id"}} for key, c in catalog.items()]
    counts, evaluated, score, coverage = metrics(rows)
    gaps = sorted((r for r in rows if r["status"] in ("Non-compliant", "Partially compliant")), key=lambda r: (-priority(r)[0], -int(priority(r)[1]), r["control_id"]))
    warnings = [f"{r['control_id']}: no evidence reference" for r in rows if r["status"] in SCORES and not r["evidence_reference"]]
    warnings += [f"{r['control_id']}: exclusion needs justification in findings" for r in rows if r["status"] == "Not applicable" and not r["findings"]]
    report = ["# GRC Gap Analysis Report", "", "Educational assessment — not legal compliance certification.", ""]
    for field in ("Organization", "Assessment scope", "Assessor", "Assessment date"):
        report.append(f"- **{field}:** {md(metadata.get(field))}")
    report += ["", "## Executive summary", "", f"- Controls: {len(rows)}", f"- Evaluated: {evaluated}", f"- Implementation score: {pct(score)}", f"- Assessment coverage: {pct(coverage)}", f"- Identified gaps: {len(gaps)}", f"- Data quality warnings: {len(warnings)}", ""]
    report += [f"- {s}: {counts[s]}" for s in STATUSES]
    report += ["", "Scores: compliant = 1, partial = 0.5, non-compliant = 0. Not assessed and not applicable are excluded from the score. Coverage is evaluated / (total - not applicable).", ""]
    if not evaluated:
        report += ["**No controls have been evaluated. No implementation conclusion can be drawn.**", ""]
    report += ["## Results by domain", "", "| Domain | Evaluated | Applicable | Score | Coverage | Gaps |", "|---|---:|---:|---:|---:|---:|"]
    for domain in sorted({r['domain'] for r in rows}):
        group = [r for r in rows if r["domain"] == domain]
        c, e, s, cov = metrics(group)
        report.append(f"| {md(domain)} | {e} | {len(group)-c['Not applicable']} | {pct(s)} | {pct(cov)} | {c['Non-compliant']+c['Partially compliant']} |")
    report += ["", "## Prioritized remediation plan", "", "Ordered by catalog criticality, then non-compliant before partial. Validate priorities with actual business impact and likelihood.", "", "| ID | Control | Criticality | Status | Finding | Action | Owner | Deadline |", "|---|---|---|---|---|---|---|---|"]
    for r in gaps:
        action = r["corrective_action"] or r["remediation"]
        report.append("| " + " | ".join(map(md, (r["control_id"], r["control_name"], r["criticality"], r["status"], r["findings"], action, r["action_owner"], r["target_date"]))) + " |")
    if not gaps:
        report += ["", "No gaps recorded in evaluated controls; this does not establish full compliance."]
    report += ["", "## Data quality warnings", ""] + ([f"- {md(w)}" for w in warnings] or ["No missing evidence references or exclusion justifications detected by these basic checks."])
    report += ["", "## Limitations", "", "Results are based on assessor-entered statuses, not automated testing of evidence. Framework mappings are indicative and require individual validation. Scores are unweighted implementation indicators, not legal compliance or risk acceptance decisions.", ""]
    output.mkdir(parents=True, exist_ok=True)
    (output / "audit_report.md").write_text("\n".join(report), encoding="utf-8")
    fields = ["control_id", "domain", "control_name", "criticality", "status", "nis2_article", "iso27001", "anssi", "nist_csf", "evidence_reference", "expected_evidence", "findings", "risk_description", "corrective_action", "action_owner", "target_date"]
    with (output / "remediation_plan.csv").open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for r in gaps:
            entry = {k: safe_csv(r.get(k)) for k in fields}
            entry["corrective_action"] = safe_csv(r["corrective_action"] or r["remediation"])
            writer.writerow(entry)
    print(f"Controls: {len(rows)} | Evaluated: {evaluated} | Score: {pct(score)} | Coverage: {pct(coverage)} | Gaps: {len(gaps)}")
    print(f"Reports saved to: {output.resolve()}")
    return score, coverage, gaps


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=ROOT / "data" / "controls_mapping.csv")
    parser.add_argument("--assessment", type=Path, default=ROOT / "templates" / "compliance_assessment.xlsx")
    parser.add_argument("--output", type=Path, default=ROOT / "reports")
    args = parser.parse_args()
    try:
        catalog = read_catalog(args.catalog)
        assessment, metadata = read_assessment(args.assessment)
        generate(catalog, assessment, metadata, args.output)
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(1, f"Error: {exc}\n")


if __name__ == "__main__":
    main()
