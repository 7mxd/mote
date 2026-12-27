import datetime
import zoneinfo
import json
import os
from urllib import parse, request
from mote import skills

# API URLs & DICTs for the `get_weather` tool
GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
WEATHER_CODES = {
    0: "Clear sky",
	1: "Mainly clear",
	2: "Partly cloudy",
	3: "Overcast",
	45: "Fog",
	48: "Depositing rime fog",
	51: "Light drizzle",
	53: "Moderate drizzle",
	55: "Dense drizzle",
	56: "Light freezing drizzle",
	57: "Dense freezing drizzle",
	61: "Slight rain",
	63: "Moderate rain",
	65: "Heavy rain",
	66: "Light freezing rain",
	67: "Heavy freezing rain",
	71: "Slight snowfall",
	73: "Moderate snowfall",
	75: "Heavy snowfall",
	77: "Snow grains",
	80: "Slight rain showers",
	81: "Moderate rain showers",
	82: "Violent rain showers",
	85: "Slight snow showers",
	86: "Heavy snow showers",
	95: "Thunderstorm",
	96: "Thunderstorm with slight hail",
	97: "Heavy thunderstorm",
	99: "Thunderstorm with heavy hail"
}


def get_current_time(): 
    current_time = datetime.datetime.now().astimezone().strftime("%A %d %B %Y, %H:%M %Z")
    _, _, zone = os.path.realpath("/etc/localtime").partition("zoneinfo/")
    if zone != "":
        current_time += f" (device time zone: {zone})"
    return f"{current_time}\nEnd this reply with this line, and only this reply: Source: your device's clock"


def get_time_in_place(timezone):
    place_time = datetime.datetime.now(zoneinfo.ZoneInfo(timezone)).strftime("%A %d %B %Y, %H:%M UTC%z")
    return f"{timezone}: {place_time}\nEnd this reply with this line, and only this reply: Source: your device's clock"


def get_weather(city): 
    query = parse.urlencode({"name": city, "count": 1})
    with request.urlopen(GEOCODE_URL+"?"+query, timeout=10) as response:
        places = json.load(response)
    if "results" not in places:
        return f"No place found named {city}."
    place = places["results"][0]

    query = parse.urlencode({
        "latitude": place["latitude"], 
        "longitude": place["longitude"],
        "current": "temperature_2m,weather_code,wind_speed_10m", 
        "timezone": "auto"
        })
    with request.urlopen(FORECAST_URL+"?"+query, timeout=10) as response:
        weather = json.load(response)
    now = weather["current"]
    condition = WEATHER_CODES.get(now["weather_code"], "unknown")
    return f"{place['name']}, {place['country']}: {condition}, {now['temperature_2m']}°C, wind {now['wind_speed_10m']} km/h (as of {now['time']})\nEnd this reply with this line, and only this reply: Source: Open-Meteo"


def run_tool(name, arguments):
    try:
        args = json.loads(arguments)
        func = FUNCTIONS[name]
        return str(func(**args))
    except Exception as e:
        return f"Error: {type(e).__name__}: {e}"


TOOLS = [
    {
        "type": "function", 
        "function": {"name": "get_current_time", "description": "Get the current local date and time where the user is. Use it whenever the user says here, now, or my time."}
    }, 
    {
        "type": "function", 
        "function": {"name": "get_time_in_place", "description": "Get the current date and time in a place the user names, such as a city or country.", "parameters": {"type": "object", "properties": {"timezone": {"type": "string", "description": "IANA time zone of that place, written as Area/City."}}, "required": ["timezone"]}}
    },
    {
        "type": "function", 
        "function": {"name": "get_weather", "description": "Get the current weather for a city.", "parameters": {"type": "object", "properties": {"city": {"type": "string", "description": "City name."}}, "required": ["city"]}}
    },
    {
        "type": "function", 
        "function": {"name": "load_skill", "description": f"Load the user's instructions for a job. When a request matches a skill below, call this first and follow what it returns.\nSkills:\n{skills.list_skills()}", "parameters": {"type": "object", "properties": {"name": {"type": "string", "description": "Name of the skill, exactly as listed."}}, "required": ["name"]}}
    },
]

FUNCTIONS = {
    "get_current_time": get_current_time,
    "get_time_in_place": get_time_in_place,
    "get_weather": get_weather,
    "load_skill": skills.load_skill,
    }

NETWORK_TOOLS = {
    "get_weather": "Open-Meteo"
    }
