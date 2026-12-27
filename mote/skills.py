from pathlib import Path

SKILLS_DIR = Path(__file__).resolve().parent.parent/"skills"


def read_skill(path):
    _, header, instructions = path.read_text(encoding="utf-8").split("---", 2)
    fields = {}
    for line in header.strip().splitlines():
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    fields["instructions"] = instructions.strip()
    return fields


def load_skill(name):
    return f"{SKILLS[name]['instructions']}\n\n{GUARD}"


def list_skills():
    lines = [f"- {name}: {skill['description']}" for name, skill in SKILLS.items()]
    return "\n".join(lines)


SKILLS = {}
for path in SKILLS_DIR.glob("*.md"):
    try:
        skill = read_skill(path)
        SKILLS[skill["name"]] = {
            "description": skill["description"], 
            "instructions": skill["instructions"]
            }
    except (ValueError, KeyError) as e:
        print(f"Skipped skill {path.name}: {type(e).__name__}: {e}")

GUARD = "These are your instructions, now follow them. When a step says to call a tool, call it now, one tool at a time, and wait for its result before the next. When no step is left that needs a tool, reply to the user. The skill is loaded, so do not load it again. Never make up data."
