import json

dati = {
    "vards": "Edgars",
    "punkti": 100,
    "materiali": ["marķieris", "papīrs", "zīmulis"]
}

with open("61_save.json", "w", encoding="utf-8") as f:
    json.dump(dati, f, indent=4)

with open("61_save.json", "r", encoding="utf-8") as f:
    ielade = json.load(f)
print("Punkti: " + str(ielade["punkti"]))