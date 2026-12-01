import json
import sys

sys.stdout.reconfigure(encoding="utf-8")


with open("64_scores.json", "r", encoding="utf-8") as f:
    top = json.load(f)

kopa = 0
for ieraksts in top:
    kopa += ieraksts["punkti"]

print("Summa:", kopa)
print(f"Vidējais: {kopa / len(top):.1f}")

biezums = {}
for ieraksts in top:
    biezums[ieraksts["vards"]] = biezums.get(ieraksts["vards"], 0) + 1

for vards, skaits in biezums.items():
    print(vards, skaits)




statistika = {"Mežs": 15, "Ala": 8, "Pils": 3}

for vieta, skaits in statistika.items():
    stabins = "#" * skaits
    print(f"{vieta:10} {stabins}")
# Skaitlis aiz kola nosaka, cik rakstzīmes plats ir lauks - īsākus vārdus aizpilda ar atstarpēm.


lielaka_vieta = max(statistika, key=statistika.get)
lielakais = statistika[lielaka_vieta]
visi = sum(statistika.values())
procenti = lielakais / visi * 100

print(lielaka_vieta, lielakais)
print(f"{procenti:.1f}% no visiem gadījumiem")

# Secinājums: 57.7% spēlētāju (15 no 26) nonāk Mežā.
# Ieteikums: padarīt Alu un Pili interesantākas, lai spēlētāji izmēģinātu arī tās.
