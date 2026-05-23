"""Tests for exchange rate API module."""

import pytest
import json
from pathlib import Path
from unittest.mock import patch, MagicMock
from src.api import ExchangeRateAPI


MOCK_RATES = {
    "EUR": 0.85,
    "GBP": 0.73,
    "JPY": 110.0,
    "CLP": 950.0,
    "USD": 1.0,
}


def mock_fetch_success(self, base_currency, url):
    return MOCK_RATES


class TestExchangeRateAPI:

    def test_convert_same_currency(self, tmp_path):
        api = ExchangeRateAPI(cache_dir=str(tmp_path))
        with patch.object(api, '_fetch_from_api', mock_fetch_success):
            result, rate = api.convert(100, "USD", "USD")
            assert result == 100.0
            assert rate == 1.0

    @patch.object(ExchangeRateAPI, '_fetch_from_api', mock_fetch_success)
    def test_convert_usd_to_eur(self, tmp_path):
        api = ExchangeRateAPI(cache_dir=str(tmp_path))
        result, rate = api.convert(100, "USD", "EUR")
        assert result == 85.0
        assert rate == 0.85

    @patch.object(ExchangeRateAPI, '_fetch_from_api', mock_fetch_success)
    def test_convert_usd_to_clp(self, tmp_path):
        api = ExchangeRateAPI(cache_dir=str(tmp_path))
        result, rate = api.convert(1, "USD", "CLP")
        assert result == 950.0
        assert rate == 950.0

    @patch.object(ExchangeRateAPI, '_fetch_from_api', mock_fetch_success)
    def test_convert_invalid_currency(self, tmp_path):
        api = ExchangeRateAPI(cache_dir=str(tmp_path))
        with pytest.raises(ValueError, match="not found"):
            api.convert(100, "USD", "XYZ")

    @patch.object(ExchangeRateAPI, '_fetch_from_api', mock_fetch_success)
    def test_cache_is_written(self, tmp_path):
        api = ExchangeRateAPI(cache_dir=str(tmp_path))
        api.get_rates("USD")
        cache_file = tmp_path / ".exchange_cache.json"
        assert cache_file.exists()

    @patch.object(ExchangeRateAPI, '_fetch_from_api', mock_fetch_success)
    def test_cache_is_read(self, tmp_path):
        api = ExchangeRateAPI(cache_dir=str(tmp_path))
        api.get_rates("USD")
        rates = api.get_rates("USD")
        assert rates == MOCK_RATES

    @patch.object(ExchangeRateAPI, '_fetch_from_api', return_value=None)
    def test_api_failure_with_no_cache(self, mock_fetch, tmp_path):
        api = ExchangeRateAPI(cache_dir=str(tmp_path))
        with pytest.raises(ConnectionError):
            api.get_rates("USD")

    @patch.object(ExchangeRateAPI, '_fetch_from_api', mock_fetch_success)
    def test_get_available_currencies(self, tmp_path):
        api = ExchangeRateAPI(cache_dir=str(tmp_path))
        currencies = api.get_available_currencies()
        assert "EUR" in currencies
        assert "USD" in currencies
        assert isinstance(currencies, list)

    @patch.object(ExchangeRateAPI, '_fetch_from_api', mock_fetch_success)
    def test_convert_large_amount(self, tmp_path):
        api = ExchangeRateAPI(cache_dir=str(tmp_path))
        result, rate = api.convert(1000000, "USD", "JPY")
        assert result == 110000000.0

    @patch.object(ExchangeRateAPI, '_fetch_from_api', mock_fetch_success)
    def test_convert_decimal_amount(self, tmp_path):
        api = ExchangeRateAPI(cache_dir=str(tmp_path))
        result, rate = api.convert(0.5, "USD", "EUR")
        assert result == 0.425
