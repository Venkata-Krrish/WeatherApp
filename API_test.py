import requests

url = "https://api.open-meteo.com/v1/forecast"

parameters = {
    "latitude": 17.3850,
    "longitude": 78.4867,
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
}

response = requests.get(url, params=parameters)

print(response.status_code)
print(response.json())

data = response.json()

temperature = data['current']['temperature_2m']
humidity = data['current']['relative_humidity_2m']
wind_speed = data['current']['wind_speed_10m']

print("Weather report")
print("-" * 20)
print("Temperature: ", temperature, "°C")
print("Humidity: ", humidity, "%")
print("Wind speed: ", wind_speed, "km/h")