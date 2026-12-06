"""Client for Banco Central do Brasil SGS time-series API."""

from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from typing import Any

import requests

BASE_URL = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{series}/dados"
SELIC_DAILY_SERIES = 432


class BCBAPIError(RuntimeError):
    """Raised when the BCB API returns an invalid response."""


def fetch_selic(start_date: date, end_date: date, timeout: int = 30) -> list[dict[str, Any]]:
    """Fetch daily Selic observations (SGS series 432) for an inclusive date range."""
    if start_date > end_date:
        raise ValueError("start_date must be on or before end_date")

    params = {
        "formato": "json",
        "dataInicial": start_date.strftime("%d/%m/%Y"),
        "dataFinal": end_date.strftime("%d/%m/%Y"),
    }
    try:
        response = requests.get(BASE_URL.format(series=SELIC_DAILY_SERIES), params=params, timeout=timeout)
        response.raise_for_status()
        payload = response.json()
    except (requests.RequestException, ValueError) as exc:
        raise BCBAPIError(f"Failed to retrieve Selic series from BCB: {exc}") from exc

    if not isinstance(payload, list):
        raise BCBAPIError("Unexpected BCB response: expected a JSON array")

    observations: list[dict[str, Any]] = []
    for item in payload:
        try:
            observation_date = datetime.strptime(item["data"], "%d/%m/%Y").date()
            value = Decimal(str(item["valor"]).replace(",", "."))
        except (KeyError, TypeError, ValueError, InvalidOperation) as exc:
            raise BCBAPIError(f"Invalid observation returned by BCB: {item!r}") from exc
        if not value.is_finite():
            raise BCBAPIError(f"Non-finite value returned by BCB: {item!r}")
        observations.append({"date": observation_date, "value": value})

    observations.sort(key=lambda row: row["date"])
    if len({row["date"] for row in observations}) != len(observations):
        raise BCBAPIError("BCB response contains duplicated observation dates")
    return observations
