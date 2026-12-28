<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/mote-banner-dark.svg">
  <img alt="Six Motes, each in its own colour and mood, next to the word mote" src="assets/brand/mote-banner.svg">
</picture>

# Mote

Mote is the backend of a personal AI agent that runs on a **local, open-weight LLM**. The
model, the conversation and the agent loop all stay on your own machine.

It is built **from scratch, by hand**, with no agent framework. Every part of the engine is
written line by line, as a way to learn and to show how agents work underneath.

> A *Mote* is the agent "species." You adopt one and give *your* Mote its own name and
> character. The brand is the kind; the name is yours.

## Why this exists

Most "build an AI agent" tutorials hand you a framework and you never see the loop. Mote
goes the other way: the **agent harness** (the plan → act → observe loop), **tool calling**
and **reusable skills** are all hand-written in plain Python against a local
OpenAI-compatible endpoint.

## What works today

Mote currently runs as a chat in the terminal.

- **Tools:** the current time, the time in another place, and the current weather.
- **Approval gate:** before a tool sends anything to an outside service, Mote shows exactly
  what will be sent and asks you. You can allow it once, always allow that tool, or say
  no. Typing `/reset-approvals` makes Mote ask again for every tool.
- **Sources:** tool results carry their source, and Mote cites it at the end of the reply.
- **Skills:** each skill is a Markdown file in [`skills/`](skills/), loaded only when a
  request needs it. The first one is [`morning-brief`](skills/morning-brief.md).

<p align="center">
  <img alt="Mote asks before sending a city name to a weather service, then looks pleased after a yes" src="assets/brand/mote-gate.gif" width="560">
</p>

## Run it

You need [Ollama](https://ollama.com) and Python. Mote is developed on macOS with
Python 3.13.

```bash
ollama pull qwen3:8b
git clone https://github.com/7mxd/mote.git
cd mote
python3 -m venv .venv
source .venv/bin/activate
pip install openai
python -m mote
```

Keep Ollama running, then try `morning brief`. Type `exit` to leave.

To use another model or endpoint, set the environment variables listed in
[`.env.example`](.env.example). Mote reads them from your shell and does not load a `.env`
file by itself.

## Stack

- **Model:** currently [Qwen3](https://ollama.com/library/qwen3) 8B (Apache-2.0), served
  locally by [Ollama](https://ollama.com) through its OpenAI-compatible API.
- **Language:** Python, using the standard library and the `openai` client. No agent
  framework.
- **Weather data:** [Open-Meteo](https://open-meteo.com).

## The build ladder

Each rung adds one capability.

| Rung | Capability | Status |
|------|-----------|--------|
| M0 | Local model answers a single prompt | Done |
| M1 | The harness loop (think → act → observe) | Done |
| M2 | First tool and human approval gate, with source citations | Done |
| M3 | Reusable skills loaded from files | Done |
| M4 | Memory across runs | Planned |
| M5 | Background jobs (proactive, nobody waiting) | Planned |

## Where it is going

This repository stays the backend. Other parts will connect to it:

- **WhatsApp (goal):** talk to your Mote from WhatsApp, either directly or with Hermes as
  the link between the two.
- **Frontend (future idea):** an interface for Mote, in its own repository.

Neither of these is built yet. Messages sent through WhatsApp pass through its servers, so
the privacy section below will be updated before that link is released.

## Privacy

- **No conversation or private data** is stored on any server we run.
- The only things that can ever leave your device:
  - a single Q+A you **explicitly** send via a transparent "Report" button (not built yet);
  - feature-level usage counts, **never** content (not built yet);
  - the inputs of a tool call that needs an outside service (for example, a city name
    sent to a weather service), shown to you in full every time. You approve each
    call, or choose to always allow that tool, which you can undo at any time. As with
    any web request, that service also sees your IP address.

## Status

Early and in active construction. Built in public, commit by commit.

## License

[AGPL-3.0](LICENSE).

## Author

Built by Ahmed Radhi ([@7mxd](https://github.com/7mxd)).
