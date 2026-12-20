import datetime
import json


def get_current_time(): 
    current_time = datetime.datetime.now().astimezone().strftime("%A %d %B %Y, %H:%M %Z")
    return current_time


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
        "function": {"name": "get_current_time", "description": "Get the current local date and time on the user's device."}
    }, 
    {
        "type": "function", 
        "function": {"name": "get_weather", "description": "Get the current weather for a city.", "parameters": {"type": "object", "properties": {"city": {"type": "string", "description": "City name, e.g. Abu Dhabi"}}, "required": ["city"]}}
    },
]

FUNCTIONS = {"get_current_time": get_current_time}
