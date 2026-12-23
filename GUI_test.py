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
        text=f"""
        City: {weather['city']}

        Condition: {weather['condition']}

        Temperature: {weather['temperature']} °C

        Humidity: {weather['humidity']} %

        Wind Speed: {weather['wind_speed']} km/h
        """,
        fg="white"
    )

    forecast_text = "-" * 5 + " " + "5-DAY FORECAST" + " " + "-" * 5 + "\n"

    for day in weather["forecast"]:
        forecast_text += (
            f"\nDate: {day['date']}\n"
            f"Condition: {day['condition']}\n"
            f"Maximum: {day['max_temp']} °C\n"
            f"Minimum: {day['min_temp']} °C\n"
            + "-" * 30
            + "\n"
        )
    #print(forecast_text)
    forecast_textbox.delete("1.0", tk.END)

    forecast_textbox.insert(
        tk.END,
        forecast_text
    )

root = tk.Tk()

root.title("WeatherApp")
root.geometry("700x500")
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

city_input.bind("<Return>", lambda event: search_weather())

current_frame = tk.Frame(
    root,
    bg="#334155",
    padx=45,
    pady=25
)

current_frame.pack(pady=15)

result_label = tk.Label(
    current_frame,
    text="Weather information will appear here",
    font=("Arial", 13),
    fg="white",
    bg="#334155",
    justify="left"
)

result_label.pack()

# forecast_label = tk.Label(
#     root,
#     text="5-Day Forecast will appear here",
#     font=("Arial", 11),
#     fg="white",
#     bg="#1E293B",
#     justify="left"
# )

# forecast_label.pack(pady=15)

forecast_frame = tk.Frame(
    root,
    bg="#1E293B",
)

forecast_frame.pack(pady=15)

forecast_textbox = tk.Text(
    forecast_frame,
    height=10,
    width=55,
    font=("Arial", 11),
    bg="#0F172A",
    fg="white",
    wrap="word"
)

forecast_textbox.pack(side="left", padx=5)

scrollbar = tk.Scrollbar(
    forecast_frame,
    orient="vertical",
    command=forecast_textbox.yview
)

scrollbar.pack(side="right", fill="y")

forecast_textbox.config(
    yscrollcommand=scrollbar.set
)

#------ /|\ for scrolling mech -------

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