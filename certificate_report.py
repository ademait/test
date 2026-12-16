"""Report the validity window encoded in a PEM certificate."""

import argparse
import json
from pathlib import Path

from cryptography import x509


def _validity_window_utc(certificate):
    """Adapt a certificate's UTC validity properties to a report window."""
    return certificate.not_valid_before_utc, certificate.not_valid_after_utc


def certificate_report(path):
    certificate = x509.load_pem_x509_certificate(Path(path).read_bytes())
    valid_from, valid_until = _validity_window_utc(certificate)
    return {
        "valid_from": valid_from.isoformat(timespec="seconds").replace("+00:00", "Z"),
        "valid_until": valid_until.isoformat(timespec="seconds").replace("+00:00", "Z"),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate")
    args = parser.parse_args()
    print(json.dumps(certificate_report(args.certificate)))
