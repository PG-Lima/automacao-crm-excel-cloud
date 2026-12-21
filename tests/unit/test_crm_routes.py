import asyncio
from types import SimpleNamespace

import pytest

from crm_cloud_demo.apps.crm.routes import download_report


@pytest.mark.parametrize(
    ("language", "start_date", "end_date", "expected_message"),
    [
        (
            "pt",
            "not-a-date",
            "2026-01-01",
            "Informe datas válidas no formato AAAA-MM-DD.",
        ),
        (
            "en",
            "not-a-date",
            "2026-01-01",
            "Enter valid dates using the YYYY-MM-DD format.",
        ),
        (
            "pt",
            "2026-02-01",
            "2026-01-01",
            "A data inicial não pode ser posterior à data final.",
        ),
        (
            "en",
            "2026-02-01",
            "2026-01-01",
            "The start date cannot be later than the end date.",
        ),
    ],
)
def test_download_report_returns_safe_translated_date_errors(
    language: str,
    start_date: str,
    end_date: str,
    expected_message: str,
):
    request = SimpleNamespace(session={"username": "demo", "language": language})

    response = asyncio.run(
        download_report(request, start_date=start_date, end_date=end_date)
    )

    assert response.status_code == 400
    assert response.body.decode() == expected_message


def test_download_report_requires_authentication():
    request = SimpleNamespace(session={})

    response = asyncio.run(download_report(request, start_date="not-a-date"))

    assert response.status_code == 303
    assert response.headers["location"] == "/login"
