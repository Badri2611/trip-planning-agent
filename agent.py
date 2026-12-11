"""Trip Planner Agent: plans a multi-day itinerary by calling tools step by step.

Usage:
  python agent.py                  (interactive)
  python agent.py jaipur 3         (city and number of days)
"""
import sys
import time
from tools import search_places, get_weather, group_by_area, map_link, supported_cities

STEP_DELAY = 0.8  # pause between steps so the demo is easy to follow on screen


def step(msg):
    print(f"  → {msg}", flush=True)
    time.sleep(STEP_DELAY)


def build_itinerary(clusters, forecast):
    """Assign stops to each day: one area per day, indoor stops first on rainy days."""
    used = set()
    area_order = list(clusters.keys())
    plan = []
    for day in forecast:
        stops = []
        for area in area_order:
            candidates = [p for p in clusters[area] if p["name"] not in used]
            if not candidates:
                continue
            if day["rainy"]:
                candidates.sort(key=lambda p: p["type"] != "indoor")
            else:
                candidates.sort(key=lambda p: p["type"] != "outdoor")
            stops = candidates[:3]
            break
        used.update(s["name"] for s in stops)
        plan.append({"day": day["day"], "weather": day["summary"], "rainy": day["rainy"], "stops": stops})
    return plan


def print_itinerary(city, plan):
    print("\n" + "=" * 60)
    print(f"  YOUR {len(plan)}-DAY ITINERARY: {city.title()}")
    print("=" * 60)
    for day in plan:
        print(f"\nDay {day['day']}  ({day['weather']})")
        if day["rainy"]:
            print("  Rain expected: indoor stops moved to the front.")
        if not day["stops"]:
            print("  No more attractions left to schedule.")
            continue
        for s in day["stops"]:
            print(f"  • {s['name']} [{s['type']}] - {s['hours']}")
            print(f"    {s['description']}")
        print(f"  Map: {map_link(city, day['stops'])}")
    print()


def run_agent(city, days):
    city = city.strip().lower()
    if city not in supported_cities():
        print(f"Sorry, '{city}' is not in the data. Try: {', '.join(supported_cities())}")
        return

    print(f"\nPlanning a {days}-day trip to {city.title()}...\n")

    step(f"Finding top attractions in {city.title()}...")
    places = search_places(city)
    step(f"Found {len(places)} places.")

    step(f"Checking the {days}-day weather forecast...")
    forecast = get_weather(city, days)
    for f in forecast:
        print(f"      Day {f['day']}: {f['summary']}")

    step("Grouping sights by area...")
    clusters = group_by_area(places)
    for area, items in clusters.items():
        print(f"      {area}: {len(items)} place(s)")

    step("Building your itinerary...")
    plan = build_itinerary(clusters, forecast)
    print_itinerary(city, plan)


def main():
    if len(sys.argv) == 3:
        run_agent(sys.argv[1], int(sys.argv[2]))
        return
    print("Trip Planner Agent")
    print(f"Available cities: {', '.join(c.title() for c in supported_cities())}")
    city = input("City: ").strip()
    days = int(input("Number of days (1-7): ").strip() or 3)
    run_agent(city, max(1, min(days, 7)))


if __name__ == "__main__":
    main()
