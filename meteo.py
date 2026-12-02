from datetime import datetime
import json
import requests

GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"


def fetch_json(url: str, params: dict | None = None) -> dict | None:
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as exc:
        print(f"Network/API error: {exc}")
        return None
    except ValueError:
        print("Failed to parse JSON response.")
        return None


def meteo() -> None:
    while True:
        country_input = input("Write a Country (or 'q' to quit): ").strip()
        if country_input.lower() in {"q", "quit", "exit"}:
            break

        city_input = input("Write a City: ").strip()
        if not country_input or not city_input:
            print("Country and city cannot be empty.\n")
            continue

        geo_data = fetch_json(GEO_URL, params={"name": city_input})
        if not geo_data:
            continue

        with open("geo.json", "w", encoding="utf-8") as file:
            json.dump(geo_data, file, indent=4)

        results = geo_data.get("results") or []
        if not results:
            print("City not found.\n")
            continue

        matched = [
            item
            for item in results
            if item.get("country", "").strip().lower() == country_input.lower()
        ]

        if not matched:
            print("Country search failed for this city..\n")
            continue

        option = matched[0]
        lat = option["latitude"]
        lon = option["longitude"]

        weather_data = fetch_json(
            FORECAST_URL,
            params={
                "latitude": lat,
                "longitude": lon,
                "current": "temperature_2m,rain,apparent_temperature,snowfall,is_day",
            },
        )
        if not weather_data:
            continue

        with open("meteo.json", "w", encoding="utf-8") as file:
            json.dump(weather_data, file, indent=4)

        current = weather_data.get("current")
        units = weather_data.get("current_units", {})
        if not current:
            print("Current weather data unavailable.\n")
            continue

        dt = datetime.fromisoformat(current["time"])
        is_day_value = current.get("is_day")
        if is_day_value == 1:
            day_label = "☀️ Day: Yes"
        elif is_day_value == 0:
            day_label = "🌑 Day: No"
        else:
            day_label = "🕒 Day: Unknown"

        print("=" * 38)
        print(f"Location: {option.get('name')}, {option.get('country')} ({lat}, {lon})")
        print(f"⌛ Time: {dt.strftime('%d/%m/%Y %H:%M')}")
        print(
            f"🌡️ Temperature: {current.get('temperature_2m')} {units.get('temperature_2m', '')}"
        )
        print(
            f"🌡️ Apparent Temperature: {current.get('apparent_temperature')} {units.get('apparent_temperature', '')}"
        )
        print(day_label)
        print(f"🌧️ Rain: {current.get('rain')} {units.get('rain', '')}")
        print(f"❄️ Snowfall: {current.get('snowfall')} {units.get('snowfall', '')}")
        print("=" * 38 + "\n")


if __name__ == "__main__":
    meteo()