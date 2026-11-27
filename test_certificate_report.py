import tempfile
import unittest
from pathlib import Path

from certificate_report import certificate_report


class CertificateReportTest(unittest.TestCase):
    def test_validity_window_is_reported_in_utc(self):
        certificate = Path(__file__).with_name("sample-certificate.pem")

        self.assertEqual(
            certificate_report(certificate),
            {
                "valid_from": "2024-02-29T08:30:00Z",
                "valid_until": "2030-08-19T17:45:12Z",
            },
        )

    def test_malformed_certificate_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            certificate = Path(directory) / "malformed.pem"
            certificate.write_bytes(b"invalid certificate")

            with self.assertRaises(ValueError):
                certificate_report(certificate)
