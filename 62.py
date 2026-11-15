import csv

with open('62_pasaule.csv', mode='r', encoding='utf-8') as f:

    lasitajs = csv.DictReader(f)
    rindas = list(lasitajs)

    for rinda in rindas:
        print(f"ID: {rinda['id']} | Izvēle: {rinda['izvele_a']}")
        print(f"Apraksts: {rinda['teksts'][:30]}...")
        print("-" * 20)


    visi_id = []

    for rinda in rindas:
        visi_id.append(rinda['id'])

    for rinda in rindas:
        merkis = rinda['merkis_a']

        if merkis not in visi_id:
            print(f"Brīdinājums! ID {merkis} neeksistē!")
