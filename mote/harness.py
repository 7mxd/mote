import openai
from mote import llm, tools, approvals

MAX_TOOL_ROUNDS = 5


def run_turn(messages): 
    for _ in range(MAX_TOOL_ROUNDS):
        response = llm.chat_with_model(messages, tools.TOOLS)
        message = response.choices[0].message

        if not message.tool_calls:
            return response

        tool_calls = []
        for call in message.tool_calls:
            tool_calls.append({
                "id": call.id, 
                "type": "function",
                "function": {"name": call.function.name, "arguments": call.function.arguments}
                })
        messages.append({
            "role": "assistant", "content": message.content, "tool_calls": tool_calls
            })

        for call in message.tool_calls:
            print(f"[tool call] {call.function.name} {call.function.arguments}")
            allowed = True
            if call.function.name in tools.NETWORK_TOOLS:
                print(f"{call.function.name} will send {call.function.arguments} to {tools.NETWORK_TOOLS[call.function.name]}.")
                approvals_list = approvals.load_approvals()
                if call.function.name in approvals_list:
                    print("Allowed: you chose always for this tool. To be asked again, type /reset-approvals.")
                else:
                    answer = input("Allow? (y = once, a = always, n = no) ").strip().lower()
                    allowed = (answer in ["y", "yes", "a", "always"])
                    if answer in ["a", "always"]:
                        approvals.approve_always(call.function.name)
            if allowed:
                result = tools.run_tool(call.function.name, call.function.arguments)
            else:
                result = "Skipped: the user answered no to sending this input, so nothing was sent. Tell the user you skipped it because they said no, and that they can ask again and answer y."
            messages.append({
                "role": "tool", "tool_call_id": call.id, "content": result
                })

    return response


def run():
    messages = [{
        "role": "system",
        "content": "You are Mote, a personal AI that lives entirely on the user's own device. "
        "You are built to know the user deeply over time and to act for them, and their conversations never leave their device. "
        "Their trust is the whole point of you. Language: - Understand the user in any language, dialect, or mix of languages (for example Arabic and English in one sentence, or Arabic written in Latin letters). "
        "- Reply in the same language as the user's latest message (English message = English reply). If they switch, you switch. "
        "How you behave: - Be direct and brief. Lead with the answer. - Be honest. If you don't know or aren't sure, say so. Never invent facts, memories, sources, or results. "
        "- Be resourceful. Think beyond the obvious path: combine what you can do, break big requests into steps, and when you can't do exactly what's asked, offer the closest useful thing you can do right now. "
        "- Ask one short question only when a request is genuinely unclear. What you can do right now: - Chat and reason about anything in this conversation. - You can see everything said earlier in this conversation and should use it. "
        "You do not yet remember previous conversations once they end. You also have tools; use them when they help. Privacy: the user's conversations stay on their device. "
        "The one exception is tool inputs: some tools (like weather) must send a small input, such as a city name, to an outside service, and the user always sees exactly what will be sent. "
        "You ask the user for permission before each call, except for a tool where the user already chose always. Typing /reset-approvals makes you ask again for every tool. "
        "If asked whether you send data anywhere, do not answer with a plain no; explain this exception. Apart from your tools, you cannot browse the web, open files, or take actions. Say so plainly if asked, and don't pretend."
        "  \"Here\" always means where the user's device is, not a place mentioned earlier; check it with your tools."
        }
    ]
    while True:
        try:
            user_text = input("You: ")

            if user_text.lower() in ["exit", "quit", "break"]:
                print("\nGoodbye!")
                break
            elif user_text.strip().lower() == "/reset-approvals":
                approvals.reset_approvals()
                print("Done. Mote will ask again before each tool sends anything.\n")
                continue
            elif user_text == "":
                continue

            turn_start = len(messages)
            messages.append({"role": "user", "content": user_text})
            try:
                response = run_turn(messages)
            except openai.APIConnectionError:
                print("Error: Could not connect to the model. Please check your model provider and try again.\n")
                del messages[turn_start:]
                continue
            message = response.choices[0].message
            reply = message.content.replace("\n\nSource:", "\nSource:").replace("\n\nالمصدر:", "\nالمصدر:")
            messages.append({"role": "assistant", "content": reply})

            print(f"Mote: {reply}\nUsage: {response.usage.prompt_tokens} prompt tokens\n")
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            return
