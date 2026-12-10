"""Company identity, documented work modes and registry fallback boundaries."""

import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import Mock, patch

from src.anofm import build_jobs, fetch_offers
from src.config import COMPANY_CIF, COMPANY_NAME
from src.http_client import ScraperError
from src.runner import run
from src.storage import Store
from test_privacy import SourceClient, offer
from test_scraper import PublishingFake

TODAY = date(2026, 12, 7)


class CompanyScopeTests(unittest.TestCase):
    def test_source_identity_conflict_aborts_before_upload_or_cleanup(self):
        for changes in [{"employer_tax_code": "12345678"}, {"employer_name": "OTHER SRL"}]:
            client = Mock()
            client.json.return_value = {"statusCode": 200, "current": 1, "total": 1, "rows": [offer(**changes)]}
            with self.assertRaises(ScraperError):
                fetch_offers(client)

    def test_workmode_uses_verified_integer_ids_not_truthy_or_fractional_values(self):
        for regime, expected in [(1, 'on-site'), (4, 'hybrid'), (True, None), (1.0, None), ('4', None)]:
            with self.subTest(regime=regime):
                jobs, rejected = build_jobs([offer(work_regime_id=regime)], TODAY, 180)
                self.assertFalse(rejected)
                self.assertEqual(jobs[0].get('workmode'), expected)

    def test_company_name_mismatch_is_rejected_by_job_builder(self):
        jobs, rejected = build_jobs([offer(employer_name='OTHER SRL')], TODAY, 180)
        self.assertEqual(jobs, [])
        self.assertEqual(rejected, {'company_name_mismatch': 1})

    def test_unverified_registry_fallback_requires_explicit_active_core_status(self):
        api = PublishingFake()
        api.company_record = {"id": COMPANY_CIF, "company": COMPANY_NAME}
        with tempfile.TemporaryDirectory() as directory, patch('src.runner.validate_company', return_value={
                'cif': COMPANY_CIF, 'company': COMPANY_NAME, 'status': 'unknown', 'mode': 'config'}):
            with self.assertRaises(ScraperError):
                run(upload=True, data_dir=directory, today=TODAY, client=SourceClient(), peviitor=api)
        self.assertNotIn('upload', api.events)

    def test_empty_audit_lines_are_not_counted_as_uploaded_urls(self):
        with tempfile.TemporaryDirectory() as directory:
            (Path(directory) / 'uploaded_urls.txt').write_text('\n  \n', encoding='utf-8')
            self.assertEqual(Store(directory).uploaded, set())
