# Trip Planner Agent

A small AI-style agent that plans a multi-day trip. You give it a city and a number of days, and it works through these steps on its own:

1. **Search attractions** (tool: `search_places`)
2. **Check the weather** (tool: `get_weather`, uses the free Open-Meteo API, no key needed)
3. **Group sights by area** (tool: `group_by_area`)
4. **Build the itinerary** (rainy days get indoor stops first)
5. **Show map links** for each day (tool: `map_link`, opens Google Maps directions)

Built with Python 3 standard library only. No installs needed.

## Requirements
- Python 3.8 or newer
- Internet connection (optional; the weather falls back to an offline estimate without it)

## Run it

```bash
cd trip-planner-agent

# interactive mode
python3 agent.py

# or pass the city and days directly
python3 agent.py jaipur 3
python3 agent.py hyderabad 2
python3 agent.py goa 3
```

Supported cities: Jaipur, Hyderabad, Goa.

## Files
- `agent.py`: the agent loop, step printing, and itinerary builder
- `tools.py`: the four tools the agent calls
- `data/attractions.json`: attraction data (name, area, indoor/outdoor, hours, coordinates)

## Adding a city
Add an entry to `data/attractions.json` with `lat`, `lon`, and a `places` list. Each place needs `name`, `area`, `type` (`indoor` or `outdoor`), `hours`, `description`, `lat`, and `lon`.

## Presentation tips
- Run it once before the talk so you know the output.
- Use `jaipur 3` for the main demo. The steps print one by one, which shows the agent acting.
- If the weather is sunny, the output is clean. To show the rain logic on stage, temporarily change the `rainy` threshold in `tools.py` or pick a city and day where the offline estimate returns rain.
- Keep a screen recording as a backup in case the network is slow.

## Extending it (ideas for a stronger demo)
- Replace the attraction list with a real places API (Google Places, Foursquare).
- Use an LLM (Claude API) in `agent.py` to write a short description for each day.
- Add a budget tool that estimates entry fees.
