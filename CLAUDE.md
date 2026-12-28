# Working rules for this repo (read before doing anything)

## Division of labour — HARD RULE

**Ahmed types every backend file himself.** This repo exists to prove *he* can
build an agent harness, wire tools, and write reusable skills. If an AI writes the
backend, the entire point is destroyed.

- **AI assistant (Claude) MUST NOT write, edit, or auto-complete backend code**
  (`mote/` package, the harness loop, tools, skills, memory, jobs — any `.py` that
  runs the agent).
- **The AI assistant MAY:**
  - Explain concepts and the next step in chat, and write docs and diagrams.
  - Review code Ahmed wrote and explain what's wrong (words, not patches).
  - Write non-backend scaffolding: `README`, `LICENSE`, `.gitignore`, `.env.example`,
    CI config, this file.
  - Answer questions and sketch pseudocode on request — but Ahmed types the real thing.
- When Ahmed asks "write this for me," the assistant explains the concept and lets
  Ahmed type it. No exceptions without Ahmed explicitly overriding this rule in writing.

## The harness is hand-written — no agent framework

No LangChain, no Agents SDK, no framework that hides the plan→act→observe loop.
Plain Python against an OpenAI-compatible local endpoint. Learning the loop *is* the goal.

## Privacy (product rule, enforced in code later)

- **No conversation or private user data** is stored on any server/DB we run.
- The only data that may leave the device is:
  - (a) a single question+answer the user **explicitly** sends via a transparent
    "Report" button;
  - (b) feature-level usage telemetry (which feature, when, how often), **never** content;
  - (c) the inputs of a tool call that needs an outside service (e.g. a city name sent to
    a weather API), shown to the user in full every time, and approved by them either
    before each call or once as "always" for that tool, which they can undo at any time.
    As with any web request, that service also sees the user's IP address. Every such
    tool must be registered as a network tool and gated in code.

## Secrets

Never commit secrets. `.env` is gitignored; use `.env.example` for shape only.
