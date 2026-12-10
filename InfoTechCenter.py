
import tkinter as tk
# Gas information
gas_level = 75
mpg = 28
tank_capacity = 15

# Calculate miles until empty
miles_until_empty = (gas_level / 100) * mpg * tank_capacity

# Create main window
window = tk.Tk()
window.title("InfoTechCenter")
window.geometry("600x500")
window.configure(bg="#101820")
window.resizable(False, False)


# Clear current screen
def clear_screen():
    for widget in window.winfo_children():
        widget.destroy()


# FUEL SCREEN
def show_fuel_screen():

    clear_screen()

    # Title
    title = tk.Label(
        window,
        text="CAR INFOTECHCENTER",
        font=("Arial", 22, "bold"),
        fg="white",
        bg="#101820"
    )
    title.pack(pady=30)

    # Fuel heading
    heading = tk.Label(
        window,
        text="FUEL INFORMATION",
        font=("Arial", 16, "bold"),
        fg="#00FF99",
        bg="#101820"
    )
    heading.pack(pady=10)

    # Gas level
    gas_label = tk.Label(
        window,
        text=f"Gas Level: {gas_level}%",
        font=("Arial", 15),
        fg="white",
        bg="#101820"
    )
    gas_label.pack(pady=10)

    # MPG
    mpg_label = tk.Label(
        window,
        text=f"Fuel Efficiency: {mpg} MPG",
        font=("Arial", 15),
        fg="white",
        bg="#101820"
    )
    mpg_label.pack(pady=10)

    # Miles until empty
    miles_label = tk.Label(
        window,
        text=f"Miles Until Empty: {miles_until_empty:.0f} miles",
        font=("Arial", 15),
        fg="white",
        bg="#101820"
    )
    miles_label.pack(pady=10)

    # Low gas warning
    if gas_level <= 20:
        warning = "WARNING: LOW GAS!"
        color = "red"
    else:
        warning = "Gas Level: Good"
        color = "#00FF99"

    warning_label = tk.Label(
        window,
        text=warning,
        font=("Arial", 15, "bold"),
        fg=color,
        bg="#101820"
    )
    warning_label.pack(pady=20)


# WELCOME SCREEN
def show_welcome_screen():

    clear_screen()

    # Welcome message
    welcome = tk.Label(
        window,
        text="WELCOME ABOARD!",
        font=("Arial", 28, "bold"),
        fg="white",
        bg="#101820"
    )
    welcome.pack(pady=(65, 20))

    # Passenger greeting
    greeting = tk.Label(
        window,
        text="Hello, Passenger!",
        font=("Arial", 20, "bold"),
        fg="#00BFFF",
        bg="#101820"
    )
    greeting.pack(pady=15)

    # Information message
    message = tk.Label(
        window,
        text="Thank you for choosing to ride with us.\n\n"
             "Your comfort and safety are our priority.\n"
             "Please fasten your seatbelt before departure.\n\n"
             "Sit back, relax, and enjoy the journey!",
        font=("Arial", 13),
        fg="#D5DDE5",
        bg="#101820",
        justify="center"
    )
    message.pack(pady=15)

    # Safety reminder
    safety = tk.Label(
        window,
        text="SAFETY FIRST | COMFORT ALWAYS",
        font=("Arial", 12, "bold"),
        fg="#00FF99",
        bg="#101820"
    )
    safety.pack(pady=10)

    # FUEL BUTTON
    fuel_button = tk.Button(
        window,
        text="FUEL",
        font=("Arial", 15, "bold"),
        fg="white",
        bg="#0077CC",
        activebackground="#00BFFF",
        activeforeground="white",
        width=15,
        height=2,
        relief="flat",
        command=show_fuel_screen
    )
    fuel_button.pack(pady=15)


# LOADING SCREEN
loading_title = tk.Label(
    window,
    text="INFOTECHCENTER",
    font=("Arial", 26, "bold"),
    fg="#00BFFF",
    bg="#101820"
)
loading_title.pack(pady=(140, 15))

loading_subtitle = tk.Label(
    window,
    text="INITIALIZING SYSTEM...",
    font=("Arial", 11),
    fg="#AAB7C4",
    bg="#101820"
)
loading_subtitle.pack(pady=10)

# Progress bar background
bar_background = tk.Frame(
    window,
    bg="#303B46",
    width=350,
    height=12
)
bar_background.pack(pady=15)
bar_background.pack_propagate(False)

# Progress bar
progress_bar = tk.Frame(
    bar_background,
    bg="#00BFFF",
    width=0,
    height=12
)
progress_bar.place(x=0, y=0)

progress_text = tk.Label(
    window,
    text="0%",
    font=("Arial", 10),
    fg="white",
    bg="#101820"
)
progress_text.pack(pady=5)


# Loading animation
def load_system(progress=0):

    if progress <= 100:
        progress_bar.config(
            width=int(350 * progress / 100)
        )
        progress_text.config(text=f"{progress}%")

        window.after(40, load_system, progress + 2)

    else:
        show_welcome_screen()


# Start loading
load_system()

# Keep window open
from tkinter import messagebox
import urllib.request
import urllib.parse
import json
import threading
from datetime import datetime

# =====================================
# INFOTECHCENTER WEATHER BRANCH
# =====================================

window = tk.Tk()
window.title("InfoTechCenter - Weather")
window.geometry("700x750")
window.configure(bg="#101820")
window.resizable(False, False)

# Colors
BG = "#101820"
PANEL = "#1C2A38"
BLUE = "#00BFFF"
WHITE = "#FFFFFF"
GRAY = "#AAB7C4"
GREEN = "#00FF99"
RED = "#FF5555"

# =====================================
# WEATHER DESCRIPTIONS
# =====================================

def weather_description(code):
    descriptions = {
        0: "Clear Sky",
        1: "Mostly Clear",
        2: "Partly Cloudy",
        3: "Cloudy",
        45: "Foggy",
        48: "Freezing Fog",
        51: "Light Drizzle",
        53: "Drizzle",
        55: "Heavy Drizzle",
        61: "Light Rain",
        63: "Rain",
        65: "Heavy Rain",
        71: "Light Snow",
        73: "Snow",
        75: "Heavy Snow",
        77: "Snow Grains",
        80: "Rain Showers",
        81: "Heavy Showers",
        82: "Violent Showers",
        85: "Snow Showers",
        86: "Heavy Snow Showers",
        95: "Thunderstorm",
        96: "Thunderstorm with Hail",
        99: "Severe Thunderstorm"
    }
    return descriptions.get(code, "Unknown Conditions")


def wind_direction(degrees):
    directions = [
        "N", "NE", "E", "SE",
        "S", "SW", "W", "NW"
    ]
    return directions[round(degrees / 45) % 8]


def get_data(url):
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "InfoTechCenterWeather/1.0"}
    )

    with urllib.request.urlopen(request, timeout=15) as response:
        return json.loads(response.read().decode())


# =====================================
# MAIN TITLE
# =====================================

title = tk.Label(
    window,
    text="INFOTECHCENTER",
    font=("Arial", 25, "bold"),
    fg=BLUE,
    bg=BG
)
title.pack(pady=(20, 5))

subtitle = tk.Label(
    window,
    text="WEATHER INFORMATION CENTER",
    font=("Arial", 11),
    fg=GRAY,
    bg=BG
)
subtitle.pack(pady=5)


# =====================================
# CITY SEARCH
# =====================================

search_frame = tk.Frame(window, bg=BG)
search_frame.pack(pady=15)

city_entry = tk.Entry(
    search_frame,
    font=("Arial", 13),
    width=25,
    bg=PANEL,
    fg="gray",
    insertbackground=WHITE,
    relief="flat"
)
city_entry.pack(side="left", padx=8, ipady=8)

city_entry.insert(0, "Enter city name")


# Remove placeholder when clicked
def on_entry_click(event):
    if city_entry.get() == "Enter city name":
        city_entry.delete(0, tk.END)
        city_entry.config(fg=WHITE)


city_entry.bind("<FocusIn>", on_entry_click)


# =====================================
# SCROLLABLE WEATHER DISPLAY
# =====================================

canvas = tk.Canvas(
    window,
    bg=BG,
    highlightthickness=0
)

scrollbar = tk.Scrollbar(
    window,
    orient="vertical",
    command=canvas.yview
)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

canvas.configure(yscrollcommand=scrollbar.set)

content = tk.Frame(canvas, bg=BG)

canvas_window = canvas.create_window(
    (0, 0),
    window=content,
    anchor="nw"
)


def update_scroll(event=None):
    canvas.configure(scrollregion=canvas.bbox("all"))


def resize_content(event):
    canvas.itemconfig(canvas_window, width=event.width)


content.bind("<Configure>", update_scroll)
canvas.bind("<Configure>", resize_content)


# =====================================
# DISPLAY HELPERS
# =====================================

def section_heading(text):
    tk.Label(
        content,
        text=text,
        font=("Arial", 15, "bold"),
        fg=BLUE,
        bg=BG
    ).pack(anchor="w", padx=20, pady=(18, 8))


def information_card(text):
    card = tk.Label(
        content,
        text=text,
        font=("Arial", 11),
        fg=WHITE,
        bg=PANEL,
        justify="left",
        anchor="w",
        padx=15,
        pady=12,
        wraplength=580
    )

    card.pack(fill="x", padx=20, pady=5)


# =====================================
# WEATHER SEARCH
# =====================================

def search_weather():

    city = city_entry.get().strip()

    if not city or city == "Enter city name":
        messagebox.showwarning(
            "Missing City",
            "Please enter a city name."
        )
        return

    status_label.config(
        text="Loading weather information..."
    )

    search_button.config(state="disabled")

    threading.Thread(
        target=fetch_weather,
        args=(city,),
        daemon=True
    ).start()


# =====================================
# GET LIVE WEATHER DATA
# =====================================

def fetch_weather(city):

    try:

        # Find city coordinates
        geo_url = (
            "https://geocoding-api.open-meteo.com/v1/search?"
            + urllib.parse.urlencode({
                "name": city,
                "count": 1,
                "language": "en",
                "format": "json"
            })
        )

        geo_data = get_data(geo_url)

        # CITY NOT FOUND POPUP
        if not geo_data.get("results"):

            window.after(
                0,
                lambda: messagebox.showerror(
                    "City Not Found",
                    "Can't find city. Please check your spelling and try again."
                )
            )

            window.after(
                0,
                lambda: status_label.config(
                    text="Please enter a valid city."
                )
            )

            window.after(
                0,
                lambda: search_button.config(
                    state="normal"
                )
            )

            return

        place = geo_data["results"][0]

        latitude = place["latitude"]
        longitude = place["longitude"]

        location_name = place["name"]
        country = place.get("country", "")

        # Get weather information
        weather_url = (
            "https://api.open-meteo.com/v1/forecast?"
            + urllib.parse.urlencode({
                "latitude": latitude,
                "longitude": longitude,
                "current": (
                    "temperature_2m,"
                    "relative_humidity_2m,"
                    "apparent_temperature,"
                    "precipitation,"
                    "rain,"
                    "showers,"
                    "snowfall,"
                    "weather_code,"
                    "wind_speed_10m,"
                    "wind_direction_10m,"
                    "wind_gusts_10m"
                ),
                "hourly": (
                    "temperature_2m,"
                    "precipitation_probability,"
                    "snowfall,"
                    "weather_code,"
                    "wind_speed_10m,"
                    "visibility,"
                    "wind_gusts_10m"
                ),
                "daily": (
                    "sunrise,"
                    "sunset,"
                    "uv_index_max"
                ),
                "temperature_unit": "fahrenheit",
                "wind_speed_unit": "mph",
                "precipitation_unit": "inch",
                "timezone": "auto",
                "forecast_days": 1
            })
        )

        weather = get_data(weather_url)

        # Get official weather alerts
        alert_url = (
            "https://api.weather.gov/alerts/active?"
            + urllib.parse.urlencode({
                "point": f"{latitude},{longitude}"
            })
        )

        try:
            alert_data = get_data(alert_url)
            alerts = alert_data.get("features", [])
        except Exception:
            alerts = None

        window.after(
            0,
            lambda: display_weather(
                weather,
                location_name,
                country,
                alerts
            )
        )

    except Exception as error:

        window.after(
            0,
            lambda: show_error(str(error))
        )


# =====================================
# DISPLAY WEATHER INFORMATION
# =====================================

def display_weather(weather, city, country, alerts):

    for widget in content.winfo_children():
        widget.destroy()

    current = weather["current"]
    hourly = weather["hourly"]
    daily = weather["daily"]

    # Location
    section_heading(f"LOCATION: {city}, {country}")

    # Current weather
    section_heading("CURRENT WEATHER")

    description = weather_description(
        current["weather_code"]
    )

    information_card(
        f"{current['temperature_2m']}°F\n"
        f"{description}\n"
        f"Feels Like: {current['apparent_temperature']}°F"
    )

    # Weather details
    section_heading("WEATHER DETAILS")

    information_card(
        f"Humidity: {current['relative_humidity_2m']}%\n"
        f"Wind Speed: {current['wind_speed_10m']} MPH\n"
        f"Wind Direction: "
        f"{wind_direction(current['wind_direction_10m'])}\n"
        f"Wind Gusts: {current['wind_gusts_10m']} MPH"
    )

    # Rain and snow
    section_heading("RAIN & SNOW INFORMATION")

    current_hour = datetime.fromisoformat(
        current["time"]
    ).replace(minute=0, second=0, microsecond=0)

    times = [
        datetime.fromisoformat(t)
        for t in hourly["time"]
    ]

    index = next(
        (
            i for i, t in enumerate(times)
            if t >= current_hour
        ),
        0
    )

    rain_chance = hourly[
        "precipitation_probability"
    ][index]

    snow_amount = hourly["snowfall"][index]

    information_card(
        f"Chance of Precipitation: {rain_chance}%\n"
        f"Current Precipitation: "
        f"{current['precipitation']} inches\n"
        f"Current Rain: {current['rain']} inches\n"
        f"Snowfall Forecast: {snow_amount} cm"
    )

    # Hourly forecast
    section_heading("NEXT 5 HOURS")

    for i in range(index, min(index + 5, len(times))):

        hour = times[i].strftime("%I %p")

        information_card(
            f"{hour} | "
            f"{hourly['temperature_2m'][i]}°F | "
            f"{weather_description(hourly['weather_code'][i])}\n"
            f"Rain Chance: "
            f"{hourly['precipitation_probability'][i]}%"
        )

    # Sun information
    section_heading("SUN INFORMATION")

    sunrise = daily["sunrise"][0].split("T")[1]
    sunset = daily["sunset"][0].split("T")[1]

    information_card(
        f"Sunrise: {sunrise}\n"
        f"Sunset: {sunset}\n"
        f"UV Index: {daily['uv_index_max'][0]}"
    )

    # Visibility
    section_heading("VISIBILITY")

    visibility_km = hourly["visibility"][index]
    visibility_miles = visibility_km / 1609.34

    information_card(
        f"Estimated Visibility: {visibility_miles:.1f} miles"
    )

    # Driving conditions
    section_heading("DRIVING CONDITIONS")

    temperature = current["temperature_2m"]
    precipitation = current["precipitation"]
    snowfall = current["snowfall"]
    code = current["weather_code"]

    if snowfall > 0:
        road_message = (
            "Snow is in the weather forecast. "
            "Roads may be slippery."
        )

    elif precipitation > 0 and temperature <= 35:
        road_message = (
            "Cold precipitation is occurring. "
            "Watch for possible icy conditions."
        )

    elif precipitation > 0:
        road_message = (
            "Wet conditions are possible. "
            "Allow extra stopping distance."
        )

    elif code in [45, 48]:
        road_message = (
            "Fog is reported. Visibility may be reduced."
        )

    else:
        road_message = (
            "No current precipitation detected. "
            "Check local road reports before traveling."
        )

    information_card(road_message)

    # Severe weather alerts
    section_heading("SEVERE WEATHER ALERTS")

    if alerts is None:

        information_card(
            "Official alerts could not be retrieved."
        )

    elif len(alerts) == 0:

        information_card(
            "No active National Weather Service alerts found."
        )

    else:

        for alert in alerts[:5]:

            properties = alert["properties"]

            information_card(
                f"{properties.get('event', 'Weather Alert')}\n"
                f"Severity: {properties.get('severity', 'Unknown')}\n"
                f"{properties.get('headline') or 'See official alert details.'}"
            )

    # Driving advice
    section_heading("DRIVING WEATHER ADVICE")

    if code >= 95:

        advice = (
            "Thunderstorms detected. Follow official weather "
            "warnings and avoid unnecessary travel during "
            "dangerous conditions."
        )

    elif snowfall > 0 or (
        precipitation > 0 and temperature <= 35
    ):

        advice = (
            "Potential winter driving conditions. "
            "Check road reports and allow extra travel time."
        )

    elif precipitation > 0 or code in [45, 48]:

        advice = (
            "Weather may affect visibility or traction. "
            "Drive carefully and allow extra space."
        )

    else:

        advice = (
            "Weather conditions appear generally favorable. "
            "Always follow posted road signs and speed limits."
        )

    information_card(advice)

    # Update status
    status_label.config(
        text=f"Weather updated for {city}"
    )

    search_button.config(state="normal")

    canvas.yview_moveto(0)


# =====================================
# ERROR MESSAGE
# =====================================

def show_error(error):

    status_label.config(
        text="Unable to load weather information."
    )

    search_button.config(state="normal")

    messagebox.showerror(
        "Weather Error",
        "Unable to retrieve weather information.\n\n"
        "Please check your internet connection and try again."
    )


# =====================================
# SEARCH BUTTON
# =====================================

search_button = tk.Button(
    search_frame,
    text="GET WEATHER",
    font=("Arial", 10, "bold"),
    bg=BLUE,
    fg=BG,
    activebackground=GREEN,
    relief="flat",
    command=search_weather
)

search_button.pack(
    side="left",
    padx=5,
    ipady=8
)

# Press Enter to search
city_entry.bind(
    "<Return>",
    lambda event: search_weather()
)

# Status message
status_label = tk.Label(
    window,
    text="Enter a city to view live weather.",
    font=("Arial", 10),
    fg=GREEN,
    bg=BG
)

status_label.pack(side="bottom", pady=8)

# Start program
window.mainloop()