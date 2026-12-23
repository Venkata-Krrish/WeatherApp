from weather import get_weather

print("=" * 30)
print(" " * 5, "WEATHER APPLICATION")
print("=" * 30)

while True:
    city = input("Enter city name: ")

    if city.lower() == 'exit':
        print("\nThank you for using the weather app.\n Venkata Krrish signing off")
        break

    if not city.strip():
        print("Please enter a city name.")
        continue

    weather = get_weather(city)

    if weather is not None:
        print("\n--------- WEATHER REPORT ----------")

        print("City:", weather["city"] + ", " + weather["country"])
        print("Temperature:", weather['temperature'], "°C")
        print("Condition:", weather['condition'])
        print("Humidity:", weather['humidity'], "%")
        print("Wind Speed:", weather['wind_speed'], "km/h")

        print("-" * 30)

        print("\n", "-" * 5, "5-DAY FORECAST", "-" * 5)

        for day in weather["forecast"]:

            print("\nDate:", day["date"])
            print("Condition:", day["condition"])
            print("Maximum Temperature:", day["max_temp"], "°C")
            print("Minimum Temperature:", day["min_temp"], "°C")
            print("-" * 30)
    else:
        print("Unable to retrieve weather information.")