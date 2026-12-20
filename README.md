# Mote

A personal AI agent built **from scratch, by hand** — no agent framework hiding the
machinery. Mote runs on a **local, open-weight model** (nothing phones home), and every
part of its engine is written line by line as a way to learn — and show — how agents
actually work underneath.

> A *Mote* is the agent "species." You adopt one and give *your* Mote its own name and
> character. The brand is the kind; the name is yours.

## Why this exists

Most "build an AI agent" tutorials hand you a framework and you never see the loop. Mote
goes the other way: the **agent harness** (the plan → act → observe loop), **tool calling**,
and **reusable skills** are all hand-written in plain Python against a local
OpenAI-compatible endpoint. Each step ships a beginner-friendly lesson that explains the
idea first (*what is a harness?*) and then the code.

## Stack

- **Model:** currently [Qwen3](https://ollama.com/library/qwen3) (Apache-2.0), served
  locally via [Ollama](https://ollama.com) behind its OpenAI-compatible API.
- **Language:** Python (standard library + an OpenAI-compatible client). No agent framework.
- **Privacy:** conversations stay on your machine. See [Privacy](#privacy).

## The build ladder

Each rung adds one capability and one lesson.

| Rung | Capability |
|------|-----------|
| M0 | Local model answers a single prompt |
| M1 | The harness loop (think → act → observe) |
| M2 | First tool + human-approval gate, with source citations |
| M3 | Reusable skills loaded from files |
| M4 | Memory across runs |
| M5 | Background jobs (proactive, nobody waiting) |

On top of the engine grows the product: a customizable agent that lives across your phone
(home-screen widgets), connects to your tools, and works both live and in the background.

## Privacy

- **No conversation or private data** is stored on any server we run.
- The only things that can ever leave your device:
  - a single Q+A you **explicitly** send via a transparent "Report" button;
  - feature-level usage counts, **never** content;
  - the inputs of a tool call that needs an outside service (for example, a city name
    sent to a weather service), shown to you in full and approved by you before each
    call. As with any web request, that service also sees your IP address.

## Status

Early and in active construction. Built in public, commit by commit.

## Licenses

- **Code:** [AGPL-3.0](LICENSE).
- **Lessons** (`lessons/`): [CC BY-SA 4.0](lessons/LICENSE).

## Author

Built by Ahmed Radhi ([@7mxd](https://github.com/7mxd)).
