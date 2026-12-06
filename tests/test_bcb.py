from datetime import date
from decimal import Decimal

import pytest

from findata.sources import bcb


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload

    def raise_for_status(self):
        return None

    def json(self):
        return self.payload


def test_fetch_meta_selic_parses_and_sorts_observations(monkeypatch):
    payload = [
        {"data": "02/01/2025", "valor": "13,25"},
        {"data": "01/01/2025", "valor": "13.25"},
    ]
    monkeypatch.setattr(bcb.requests, "get", lambda *args, **kwargs: FakeResponse(payload))

    result = bcb.fetch_meta_selic(date(2025, 1, 1), date(2025, 1, 2))

    assert result == [
        {"date": date(2025, 1, 1), "value": Decimal("13.25")},
        {"date": date(2025, 1, 2), "value": Decimal("13.25")},
    ]


def test_fetch_meta_selic_rejects_invalid_date_range():
    with pytest.raises(ValueError):
        bcb.fetch_meta_selic(date(2025, 1, 2), date(2025, 1, 1))


def test_fetch_meta_selic_rejects_duplicate_dates(monkeypatch):
    payload = [
        {"data": "01/01/2025", "valor": "13,25"},
        {"data": "01/01/2025", "valor": "13,25"},
    ]
    monkeypatch.setattr(bcb.requests, "get", lambda *args, **kwargs: FakeResponse(payload))

    with pytest.raises(bcb.BCBAPIError, match="duplicated"):
        bcb.fetch_meta_selic(date(2025, 1, 1), date(2025, 1, 1))
