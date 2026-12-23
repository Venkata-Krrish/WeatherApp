import requests

weather_conditions = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snow",
    73: "Moderate snow",
    75: "Heavy snow",
    80: "Rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    95: "Thunderstorm"
}

def get_coordinates(city):

    url = "https://geocoding-api.open-meteo.com/v1/search"

    parameters = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    response = requests.get(url, params=parameters, timeout=10)
    response.raise_for_status()

    data = response.json()

    if not data.get("results"):
        return None

    location = data['results'][0]

    if location["name"].lower() != city.strip().lower():
        return None

    #print("Matched location:", location['name'])


    return location

def get_weather(city):

    try:

        coordinates = get_coordinates(city)

        if coordinates is None:
            return None

        latitude = coordinates['latitude']
        longitude = coordinates['longitude']

        url = "https://api.open-meteo.com/v1/forecast"

        parameters = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code",
            "daily": "temperature_2m_max,temperature_2m_min,weather_code",
            "forecast_days": 5,
        }

        response = requests.get(url, params=parameters, timeout=10)
        response.raise_for_status()

        data = response.json()

        current = data['current']

        daily = data['daily']

        forecast = []

        for i in range(len(daily["time"])):

            day = {
                "date" : daily['time'][i],
                "max_temp" : daily['temperature_2m_max'][i],
                "min_temp" : daily['temperature_2m_min'][i],
                "condition" : weather_conditions.get(daily["weather_code"][i], "Unknown weather condition")
            }

            forecast.append(day)

        weather_code = current['weather_code']
        condition = weather_conditions.get(weather_code, "Unknown weather condition")

        weather = {
            "city": coordinates["name"],
            "country": coordinates.get("country", ""),
            "temperature": current['temperature_2m'],
            "humidity": current['relative_humidity_2m'],
            "wind_speed": current['wind_speed_10m'],
            "condition": condition,
            "forecast": forecast
        }

        return weather

    except requests.exceptions.RequestException as error:
        print("API connection error:", error)
        return None
    
    except (KeyError, ValueError) as error:
        print("Unexpected API response:", error)
        return None
