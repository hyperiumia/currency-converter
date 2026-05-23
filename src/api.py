"""Exchange rate API client with caching and fallback."""

import json
import time
from pathlib import Path
from datetime import datetime, timedelta

import requests

from src.config import API_BASE_URL, FALLBACK_API_URL, CACHE_FILE, CACHE_MAX_AGE_HOURS


class ExchangeRateAPI:
    """Fetches and caches exchange rates from free public APIs."""

    def __init__(self, cache_dir: str = "."):
        self.cache_path = Path(cache_dir) / CACHE_FILE
        self._rates_cache = {}

    def _load_cache(self) -> dict | None:
        """Load cached rates if they exist and are fresh."""
        if not self.cache_path.exists():
            return None
        try:
            data = json.loads(self.cache_path.read_text())
            cached_time = datetime.fromisoformat(data["timestamp"])
            if datetime.now() - cached_time < timedelta(hours=CACHE_MAX_AGE_HOURS):
                return data
        except (json.JSONDecodeError, KeyError, ValueError):
            pass
        return None

    def _save_cache(self, base: str, rates: dict):
        """Save rates to cache file."""
        data = {
            "base": base,
            "rates": rates,
            "timestamp": datetime.now().isoformat(),
        }
        try:
            self.cache_path.write_text(json.dumps(data, indent=2))
        except OSError:
            pass

    def _fetch_from_api(self, base_currency: str, url: str) -> dict | None:
        """Fetch rates from a specific API endpoint."""
        try:
            response = requests.get(f"{url}{base_currency}", timeout=10)
            response.raise_for_status()
            data = response.json()
            return data.get("rates", {})
        except (requests.RequestException, ValueError):
            return None

    def get_rates(self, base_currency: str = "USD", force_refresh: bool = False) -> dict:
        """Get exchange rates, using cache when possible."""
        cache_key = base_currency.upper()

        if not force_refresh:
            cached = self._load_cache()
            if cached and cached.get("base") == cache_key:
                self._rates_cache[cache_key] = cached["rates"]
                return cached["rates"]

        if cache_key in self._rates_cache and not force_refresh:
            return self._rates_cache[cache_key]

        rates = self._fetch_from_api(cache_key, API_BASE_URL)
        if rates is None:
            rates = self._fetch_from_api(cache_key, FALLBACK_API_URL)
        if rates is None:
            cached = self._load_cache()
            if cached and cached.get("rates"):
                return cached["rates"]
            raise ConnectionError("Cannot fetch exchange rates and no cache available")

        self._rates_cache[cache_key] = rates
        self._save_cache(cache_key, rates)
        return rates

    def convert(self, amount: float, from_currency: str, to_currency: str) -> tuple[float, float]:
        """Convert amount between currencies. Returns (converted_amount, rate)."""
        from_currency = from_currency.upper()
        to_currency = to_currency.upper()

        if from_currency == to_currency:
            return amount, 1.0

        rates = self.get_rates(from_currency)

        if to_currency not in rates:
            raise ValueError(f"Currency '{to_currency}' not found")

        rate = rates[to_currency]
        converted = round(amount * rate, 4)
        return converted, rate

    def get_available_currencies(self) -> list[str]:
        """Get list of all available currencies."""
        rates = self.get_rates("USD")
        return sorted(rates.keys())
