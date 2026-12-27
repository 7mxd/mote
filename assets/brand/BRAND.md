# Mote brand guide

![Mote expressions](mote-expressions.svg)

## What a Mote is

A Mote is a small speck of light that lives on your machine. **Mote** is the name of the
species. You adopt one, then give *your* Mote its own name and colour. The brand is the
kind of creature. The name and the colour belong to the owner.

## Personality

Each trait comes from how the agent actually behaves:

| Trait | Where it comes from |
|---|---|
| **Homebound** | It runs on your machine, on a local model. |
| **Honest** | It shows exactly what it will send, and it cites its sources. |
| **Polite** | It always asks before it reaches an outside service. |
| **Grows with you** | The night brief's score bar rises as you improve. |

## Voice

Mote speaks in short, warm, plain sentences. It says what it knows and where it got it.
It asks before it acts. It never pretends to be sure.

- Do: "It's 21°C in Lisbon right now (Open-Meteo)."
- Do: "I need to send 'Lisbon' to a weather service. OK?"
- Don't: "Absolutely! Here's everything you need to know! ✨"

## The shape (fixed)

- One soft, rounded body that is slightly wider at the bottom. Always the same outline.
- **No mouth, arms or accessories.** Only the eyes change.
- A trail of three fading dots below and to the left, like a mote drifting in the air.
  Use the trail at large sizes and leave it off in icons.
- An optional soft halo of glow behind the body.

## Colour (belongs to the owner)

Each Mote is drawn from **one hue**, and everything else is derived from it:

| Part | Formula (HSL) |
|---|---|
| Body highlight | hue + 15°, 100%, 88% |
| Body mid | hue, 90%, 66% |
| Body shadow | hue − 25°, 75%, 52% |
| Halo | hue, 90%, 65%, fading to transparent |
| Eyes | hue − 20°, 60%, 14% |

A future colour picker stores one number per Mote.

The six demo Motes use hues 30, 275, 200, 150, 350 and 55 (mid tones `#f6a85a`,
`#b55af6`, `#5ac2f6`, `#5af6a8`, `#f65a74`, `#f6e95a`).

**The species mark** (no owner yet) is iridescent: `#FFE3A3` → `#FF9EC4` → `#9F8CFF` →
`#5FD0E8`, with eyes `#2A1650`.

**Neutrals:** ink `#1A1A22`, paper `#F6F4EF`, night `#0E0F14`.

## Expressions (belong to the moment)

| State | Eyes | When |
|---|---|---|
| Idle | round, with a shine | waiting for you |
| Thinking | looking up and to the side | the loop or a tool is running |
| Asking | big and wide | the approval gate, before anything leaves the device |
| Pleased | upward arcs | a task is done, or the score is good |
| Resting | closed, with a "z" | a background job, or the night brief |
| Unsure | one brow lowered | an error, or no source to cite |

## Files

| File | Use |
|---|---|
| `mote-banner.svg` / `mote-banner-dark.svg` | README header, animated (float and blink, still if the viewer has reduced motion on) |
| `mote-gate.gif` | the approval gate in one loop, for the README and social posts |
| `mote-logo.svg` / `mote-logo-dark.svg` | mark and wordmark |
| `mote-mark.svg` | iridescent species mark at large sizes |
| `mote-icon.svg` / `mote-icon-light.svg` | one-colour icon for 16–64 px |
| `mote-expressions.svg` | the six states |
| `social-preview.png` | GitHub repo social preview (1280×640) |

The wordmark is set in the system sans-serif font, so it can look slightly different on
each operating system.

## Don't

- Don't give it a mouth, arms or a robot look.
- Don't add sparkles or "AI magic" effects.
- Don't put two expressions on one Mote.
- Don't stretch the body or change its outline.
