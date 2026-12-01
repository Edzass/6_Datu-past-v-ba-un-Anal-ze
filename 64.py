import json

#with open("64_scores.json", "r", encoding="utf-8") as f: un top = json.load(f)
# SyntaxError: invalid syntax

try:
    with open("64_scores.json", "r", encoding="utf-8") as f:
        top = json.load(f)
except FileNotFoundError:
    top = []

print(top)


jauns = {"vards": "Drosmīgais", "punkti": 120}
jaunais = {"vards": "Gudrinieks", "punkti": 150}
top.append(jauns)
top.append(jaunais)

with open("64_scores.json", "w", encoding="utf-8") as f:
    json.dump(top, f, indent=4)

# Režīms "w", nevis "a", jo JSON ir viens vesels saraksts.

top.sort(key=lambda x: x["punkti"], reverse=True)

for vieta, ieraksts in enumerate(top[:5], start=1):
    print(f"{vieta}. {ieraksts['vards']} - {ieraksts['punkti']} punkti")

# Ja ierakstu ir tikai trīs, [:5] vienkārši atgriež visus trīs, bez kļūdas izvades.
