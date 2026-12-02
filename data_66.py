
import json


def ielade_jautajumus(fails="66_jautajumi.json"):
    try:
        with open(fails, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        print("Neizdevās nolasīt jautājumus.")
        return []

jautajumi = ielade_jautajumus()
print(f"Ielādēti {len(jautajumi)} jautājumi.")