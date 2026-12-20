from openai import OpenAI
from mote import config

client = OpenAI(
    base_url=config.BASE_URL,
    api_key=config.API_KEY,
)

def chat_with_model(messages, tools): 
    response = client.chat.completions.create(
        model=config.MODEL,
        messages=messages,
        tools=tools,
    )
    return response
