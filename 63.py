import csv
import sys



with open("63_pasaule.csv", mode="r", encoding="utf-8") as f:
    lasitajs = csv.DictReader(f)

    for rinda in lasitajs:
        print(repr(rinda['id'])) # ar atstarpi 
        print(repr(rinda['id'].strip()))
        print(type(int(rinda['id'].strip())))

# int('abc') ValueError?





pasaules_karte = {}
saraksts = []

with open('63_pasaule.csv', mode='r', encoding='utf-8') as f:
    lasitajs = csv.DictReader(f)
    for rinda in lasitajs:
        id_skaitlis = int(rinda['id'].strip())
        pasaules_karte[id_skaitlis] = rinda
        saraksts.append(rinda)

print(pasaules_karte[2]['teksts'])
print(len(pasaules_karte))





parbaudes = 0
for rinda in saraksts:
    parbaudes += 1
    if int(rinda['id'].strip()) == 3:
        break

print("Sarakstā pārbaudes:", parbaudes)
print("Vārdnīcā:", pasaules_karte[3]['teksts'])

# Sarakstā vajadzēja 3 pārbaudes, vārdnīcā - nevienu. Ar 50 lokācijām sarakstā būtu līdz 50 pārbaudēm.
# Saraksts ir labāks par vārdnīcu, ja dati jāapstrādā pēc kārtas.
