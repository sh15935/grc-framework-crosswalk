"""Regression tests for the educational gap analysis engine."""
import csv
import tempfile
import unittest
from pathlib import Path
from src import gap_analysis as engine

ROOT = Path(__file__).resolve().parents[1]


class GapAnalysisTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = engine.read_catalog(ROOT / 'data' / 'controls_mapping.csv')

    def test_blank_assessment(self):
        assessment, metadata = engine.read_assessment(ROOT / 'templates' / 'compliance_assessment.xlsx')
        with tempfile.TemporaryDirectory() as directory:
            score, coverage, gaps = engine.generate(self.catalog, assessment, metadata, Path(directory))
            self.assertEqual(len(self.catalog), 100)
            self.assertIsNone(score)
            self.assertEqual(coverage, 0)
            self.assertEqual(len(gaps), 0)
            self.assertTrue((Path(directory) / 'audit_report.md').is_file())

    def test_demo_assessment(self):
        assessment, metadata = engine.read_assessment(ROOT / 'examples' / 'demo_assessment.xlsx')
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            score, coverage, gaps = engine.generate(self.catalog, assessment, metadata, output)
            self.assertAlmostEqual(score, 0.66)
            self.assertAlmostEqual(coverage, 0.25)
            self.assertEqual(len(gaps), 12)
            with (output / 'remediation_plan.csv').open(encoding='utf-8-sig', newline='') as stream:
                self.assertEqual(len(list(csv.DictReader(stream))), 12)
            self.assertIn('Data quality warnings: 0', (output / 'audit_report.md').read_text(encoding='utf-8'))

    def test_excluded_controls(self):
        rows = [{'status': status} for status in ('Compliant', 'Partially compliant', 'Non-compliant', 'Not assessed', 'Not applicable')]
        _, evaluated, score, coverage = engine.metrics(rows)
        self.assertEqual(evaluated, 3)
        self.assertAlmostEqual(score, 0.5)
        self.assertAlmostEqual(coverage, 0.75)

    def test_mismatched_ids(self):
        assessment, metadata = engine.read_assessment(ROOT / 'templates' / 'compliance_assessment.xlsx')
        assessment.pop(next(iter(assessment)))
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaisesRegex(ValueError, 'Control IDs do not match'):
                engine.generate(self.catalog, assessment, metadata, Path(directory))


if __name__ == '__main__':
    unittest.main()
