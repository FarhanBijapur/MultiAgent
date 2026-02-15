import requests
import yfinance as yf


# -------- COUNTRY DATA -------- #

COUNTRY_DATA = {
    "India": {
        "currency_code": "INR",
        "currency_name": "Indian Rupee",
        "ticker": "^BSESN",
        "index_name": "BSE Sensex",
        "exchange": "Bombay Stock Exchange",
        "map": "https://maps.google.com/?q=Bombay+Stock+Exchange"
    },
    "Japan": {
        "currency_code": "JPY",
        "currency_name": "Japanese Yen",
        "ticker": "^N225",
        "index_name": "Nikkei 225",
        "exchange": "Tokyo Stock Exchange",
        "map": "https://maps.google.com/?q=Tokyo+Stock+Exchange"
    },
    "USA": {
        "currency_code": "USD",
        "currency_name": "US Dollar",
        "ticker": "^GSPC",
        "index_name": "S&P 500",
        "exchange": "New York Stock Exchange",
        "map": "https://maps.google.com/?q=New+York+Stock+Exchange"
    },
    "UK": {
        "currency_code": "GBP",
        "currency_name": "British Pound",
        "ticker": "^FTSE",
        "index_name": "FTSE 100",
        "exchange": "London Stock Exchange",
        "map": "https://maps.google.com/?q=London+Stock+Exchange"
    }
}


# -------- EXCHANGE RATE TOOL -------- #

def get_exchange_rates(currency):

    url = f"https://open.er-api.com/v6/latest/{currency}"

    try:
        data = requests.get(url, timeout=10).json()
        rates = data["rates"]

        return {
            "USD": rates.get("USD"),
            "INR": rates.get("INR"),
            "GBP": rates.get("GBP"),
            "EUR": rates.get("EUR"),
        }

    except Exception:
        return None


# -------- STOCK INDEX TOOL -------- #

def get_stock_index(ticker):

    try:
        stock = yf.Ticker(ticker)
        data = stock.history(period="1d")

        price = data["Close"].iloc[-1]

        return round(float(price), 2)

    except Exception:
        return None


# -------- WEATHER TOOL (NO API KEY 🔥) -------- #

def get_weather(city):

    try:
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
        geo_data = requests.get(geo_url, timeout=10).json()

        lat = geo_data["results"][0]["latitude"]
        lon = geo_data["results"][0]["longitude"]

        weather_url = (
            f"https://api.open-meteo.com/v1/forecast?"
            f"latitude={lat}&longitude={lon}&current_weather=true"
        )

        weather_data = requests.get(weather_url, timeout=10).json()

        temp = weather_data["current_weather"]["temperature"]
        wind = weather_data["current_weather"]["windspeed"]

        return f"{temp}°C with wind speed {wind} km/h"

    except Exception:
        return "Weather data unavailable"
