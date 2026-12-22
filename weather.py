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

    latitude = location['latitude']
    longitude = location['longitude']

    return latitude, longitude

def get_weather(city):

    coordinates = get_coordinates(city)

    if coordinates is None:
        return None

    latitude, longitude = coordinates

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
        "city": city,
        "temperature": current['temperature_2m'],
        "humidity": current['relative_humidity_2m'],
        "wind_speed": current['wind_speed_10m']
    }

    return weather

result = get_weather("Hyderabad")
print(result)