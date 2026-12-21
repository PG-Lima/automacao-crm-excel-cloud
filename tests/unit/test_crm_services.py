from datetime import date
from unittest.mock import patch

from crm_cloud_demo.apps.crm import services


def sample_records() -> list[dict]:
    return [
        {"id": "CRM-001", "data": date(2026, 12, 1)},
        {"id": "CRM-002", "data": date(2026, 12, 10)},
        {"id": "CRM-003", "data": date(2026, 12, 20)},
    ]


def test_get_deals_without_date_filters_returns_all_records():
    records = sample_records()

    with patch.object(services, "_build_demo_records", return_value=records):
        result = services.get_deals()

    assert result == records


def test_get_deals_with_only_start_date_keeps_boundary_and_later_records():
    records = sample_records()

    with patch.object(services, "_build_demo_records", return_value=records):
        result = services.get_deals(start_date=date(2026, 12, 10))

    assert [record["id"] for record in result] == ["CRM-002", "CRM-003"]


def test_get_deals_with_only_end_date_keeps_boundary_and_earlier_records():
    records = sample_records()

    with patch.object(services, "_build_demo_records", return_value=records):
        result = services.get_deals(end_date=date(2026, 12, 10))

    assert [record["id"] for record in result] == ["CRM-001", "CRM-002"]


def test_get_deals_with_both_dates_keeps_both_boundaries():
    records = sample_records()

    with patch.object(services, "_build_demo_records", return_value=records):
        result = services.get_deals(
            start_date=date(2026, 12, 10),
            end_date=date(2026, 12, 20),
        )

    assert [record["id"] for record in result] == ["CRM-002", "CRM-003"]
