import tkinter as tk
from weather import get_weather

def search_weather():
    city = city_input.get()

    if not city.strip():
        result_label.config(
            text="Please enter a city name.",
            fg="#F87171"
        )
        return

    weather = get_weather(city)

    if weather is None:
        result_label.config(
            text="City not found or unable to fetch weather.",
            fg="#F87171"
        )
        return

    result_label.config(
        text=f"""City: {weather['city']}
                Temperature: {weather['humidity']} °C
                Humidity: {weather['humidity']} %
                Wind Speed: {weather['wind_speed']} km/h""",
        fg="white"
    )

root = tk.Tk()

root.title("WeatherApp")
root.geometry("600x400")
root.configure(bg='#1E293B')

title = tk.Label(
    root,
    text="WEATHER APPLICATION",
    font=("Arial", 20, "bold"),
    fg="white",
    bg="#1E293B"
)

title.pack(pady=30)

city_input = tk.Entry(
    root,
    font=("Arial", 14),
    width=25,
    justify="center"
)

city_input.pack(pady=10)

result_label = tk.Label(
    root,
    text="Weather information will appear here",
    font=("Arial", 12),
    fg="white",
    bg="#1E293B"
)

result_label.pack(pady=20)

search_button = tk.Button(
    root,
    text="Search Weather",
    font=("Arial", 12, "bold"),
    bg="#38BDF8",
    fg="#0F172A",
    padx=15,
    pady=8,
    command=search_weather
)

search_button.pack(pady=10)



root.mainloop()