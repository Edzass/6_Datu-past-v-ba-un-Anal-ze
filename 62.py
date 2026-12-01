import csv
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open('62_pasaule.csv', mode='r', encoding='utf-8') as f:

    lasitajs = csv.DictReader(f)
    rindas = list(lasitajs)

    for rinda in rindas:
        print(f"ID: {rinda['id']} | Izvēle A: {rinda['izvele_a']} -> {rinda['merkis_a']}")
        print(f"ID: {rinda['id']} | Izvēle B: {rinda['izvele_b']} -> {rinda['merkis_b']}")
        print(f"Apraksts: {rinda['teksts'][:30]}...")
        print("-" * 20)


    visi_id = []

    for rinda in rindas:
        visi_id.append(rinda['id'])

    for rinda in rindas:
        for kolonna in ('merkis_a', 'merkis_b'):
            merkis = rinda[kolonna]

            if merkis not in visi_id:
                print(f"Brīdinājums! ID {merkis} neeksistē!")
