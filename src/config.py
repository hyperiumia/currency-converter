APP_NAME = "Currency Converter Pro"
APP_VERSION = "1.0.0"
APP_AUTHOR = "Patricio Tirado - Hyperium IA"

API_BASE_URL = "https://api.exchangerate-api.com/v4/latest/"
FALLBACK_API_URL = "https://open.er-api.com/v6/latest/"

CACHE_FILE = ".exchange_cache.json"
CACHE_MAX_AGE_HOURS = 1

POPULAR_CURRENCIES = [
    "USD", "EUR", "GBP", "JPY", "CHF", "CAD", "AUD", "CNY",
    "MXN", "BRL", "ARS", "CLP", "COP", "PEN", "SEK", "NOK",
    "DKK", "NZD", "SGD", "HKD", "KRW", "INR", "ZAR", "RUB",
]

CURRENCY_NAMES = {
    "USD": "US Dollar",
    "EUR": "Euro",
    "GBP": "British Pound",
    "JPY": "Japanese Yen",
    "CHF": "Swiss Franc",
    "CAD": "Canadian Dollar",
    "AUD": "Australian Dollar",
    "CNY": "Chinese Yuan",
    "MXN": "Mexican Peso",
    "BRL": "Brazilian Real",
    "ARS": "Argentine Peso",
    "CLP": "Chilean Peso",
    "COP": "Colombian Peso",
    "PEN": "Peruvian Sol",
    "SEK": "Swedish Krona",
    "NOK": "Norwegian Krone",
    "DKK": "Danish Krone",
    "NZD": "New Zealand Dollar",
    "SGD": "Singapore Dollar",
    "HKD": "Hong Kong Dollar",
    "KRW": "South Korean Won",
    "INR": "Indian Rupee",
    "ZAR": "South African Rand",
    "RUB": "Russian Ruble",
}

CURRENCY_SYMBOLS = {
    "USD": "$", "EUR": "E", "GBP": "GBP", "JPY": "Y",
    "CHF": "CHF", "CAD": "C$", "AUD": "A$", "CNY": "CN",
    "MXN": "MX$", "BRL": "R$", "ARS": "AR$", "CLP": "CL$",
    "COP": "CO$", "PEN": "S/", "SEK": "kr", "NOK": "kr",
    "DKK": "kr", "NZD": "NZ$", "SGD": "S$", "HKD": "HK$",
    "KRW": "W", "INR": "Rs", "ZAR": "R", "RUB": "rub",
}
