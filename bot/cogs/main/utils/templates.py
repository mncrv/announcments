import json
from pathlib import Path

def get_templates_list() -> dict:

    with open("./bot/cogs/main/json/templates.json", "r", encoding="utf-8") as f:
        templates_json = json.load(f)

    return templates_json