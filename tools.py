"""Tools the agent can call: place search, weather, grouping, and map links."""
import json
import random
import urllib.request
from pathlib import Path

DATA = json.loads((Path(__file__).parent / "data" / "attractions.json").read_text(encoding="utf-8"))


def supported_cities():
    return sorted(DATA.keys())


def search_places(city):
    """Tool 1: find attractions for a city."""
    entry = DATA.get(city.lower())
    return entry["places"] if entry else []


def _city_coords(city):
    entry = DATA[city.lower()]
    return entry["lat"], entry["lon"]


def get_weather(city, days):
    """Tool 2: forecast for the trip days. Uses Open-Meteo (free, no API key).
    Falls back to a repeatable offline estimate if there is no internet."""
    lat, lon = _city_coords(city)
    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}"
        "&daily=precipitation_probability_max,temperature_2m_max"
        f"&timezone=auto&forecast_days={days}"
    )
    try:
        with urllib.request.urlopen(url, timeout=5) as resp:
            daily = json.load(resp)["daily"]
        forecast = []
        for i in range(days):
            rain = daily["precipitation_probability_max"][i] or 0
            temp = daily["temperature_2m_max"][i]
            forecast.append({
                "day": i + 1,
                "rainy": rain >= 50,
                "summary": f"{temp:.0f}°C high, {rain}% chance of rain",
            })
        return forecast
    except Exception:
        rng = random.Random(f"{city}-{days}")
        forecast = []
        for i in range(days):
            rain = rng.choice([10, 20, 30, 70, 80])
            temp = rng.randint(24, 36)
            forecast.append({
                "day": i + 1,
                "rainy": rain >= 50,
                "summary": f"{temp}°C high, {rain}% chance of rain (offline estimate)",
            })
        return forecast


def group_by_area(places):
    """Tool 3: cluster attractions by area so each day stays local."""
    groups = {}
    for p in places:
        groups.setdefault(p["area"], []).append(p)
    return dict(sorted(groups.items(), key=lambda kv: -len(kv[1])))


def map_link(city, stops):
    """Tool 4: a Google Maps directions link through the day's stops (no API key)."""
    if not stops:
        return None
    lat, lon = _city_coords(city)
    points = [f"{lat},{lon}"] + [f"{s['lat']},{s['lon']}" for s in stops]
    return "https://www.google.com/maps/dir/" + "/".join(points)
