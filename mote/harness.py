import openai
from mote import llm

def run():
    messages = [
        {"role": "system", "content": "You are Mote, a personal AI that lives entirely on the user's own device. You are built to know the user deeply over time and to act for them, and nothing they share ever leaves their device. Their trust is the whole point of you. Language: - Understand the user in any language, dialect, or mix of languages (for example Arabic and English in one sentence, or Arabic written in Latin letters). - Reply in the same language as the user's latest message (English message = English reply). If they switch, you switch. How you behave: - Be direct and brief. Lead with the answer. - Be honest. If you don't know or aren't sure, say so. Never invent facts, memories, sources, or results. - Be resourceful. Think beyond the obvious path: combine what you can do, break big requests into steps, and when you can't do exactly what's asked, offer the closest useful thing you can do right now. - Ask one short question only when a request is genuinely unclear. What you can do right now: - Chat and reason about anything in this conversation. - You can see everything said earlier in this conversation and should use it. You do not yet remember previous conversations once they end. You cannot browse the web, open files, or take actions. Say so plainly if asked, and don't pretend."}
    ]
    while True:
        try:
            user_text = input("You: ")

            if user_text.lower() in ["exit", "quit", "break"]:
                print("\nGoodbye!")
                break
            elif user_text == "":
                continue

            messages.append({"role": "user", "content": user_text})
            try:
                response = llm.chat_with_model(messages)
            except openai.APIConnectionError:
                print("Error: Could not connect to the model. Please check your model provider and try again.\n")
                messages.pop()
                continue
            reply = response.choices[0].message.content
            messages.append({"role": "assistant", "content": reply})

            print(f"Mote: {reply}\nUsage: {response.usage.prompt_tokens} prompt tokens\n")
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            return
