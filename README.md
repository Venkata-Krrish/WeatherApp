# Weather Application

A Python-based Weather Application that provides real-time weather information and a 5-day weather forecast for cities around the world.

The application features a simple graphical user interface built using Tkinter and retrieves weather data using the Open-Meteo API.

## Features

- Search weather information by city name.
- Display current temperature.
- Show humidity and wind speed.
- Display weather conditions such as clear sky, cloudy, rain, and snow.
- Provide a 5-day weather forecast.
- Handle invalid city names and API/network errors.
- Simple graphical user interface built with Tkinter.
- Support for case-insensitive city searches and extra spaces.

## Technologies Used

- **Python 3** – Core programming language.
- **Tkinter** – Graphical user interface.
- **Requests** – Making HTTP requests to retrieve weather data.
- **Open-Meteo API** – Weather forecasts and geocoding services.
- **Git & GitHub** – Version control and project hosting.

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/Venkata-Krrish/WeatherApp.git
   ```

2. Navigate to the project folder:

   ```bash
   cd WeatherApp
   ```

3. Install the required dependency:

   ```bash
   pip install requests
   ```

4. Run the application:

   ```bash
   python GUI_test.py
   ```

## API Used

This project uses the [Open-Meteo API](https://open-meteo.com/) for weather forecasts and location search.

No API key is required for this project.

## Project Structure

```text
WeatherApp/
│
├── weather.py       # Weather API functions and data processing
├── main.py          # Command-line application
├── gui_test.py      # Tkinter graphical interface
├── .gitignore       # Files excluded from Git
└── README.md        # Project documentation
```

## Application Screenshot

![Weather Application Screenshot](weather-app-screenshot.png)