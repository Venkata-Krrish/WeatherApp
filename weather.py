import requests


def get_coordinates(city):

    url = "https://geocoding-api.open-meteo.com/v1/search"

    parameters = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    response = requests.get(url, params=parameters)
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
            "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
        }

        respoonse = requests.get(url, params=parameters)
        respoonse.raise_for_status()

        data = respoonse.json()

        current = data['current']

        weather = {
            "city": coordinates["name"],
            "country": coordinates.get("country", ""),
            "temperature": current['temperature_2m'],
            "humidity": current['relative_humidity_2m'],
            "wind_speed": current['wind_speed_10m']
        }

        return weather

    except requests.exceptions.RequestException as error:
        print("API connection error:", error)
        return None
    
    except (KeyError, ValueError) as error:
        print("Unexpected API response:", error)
        return None
