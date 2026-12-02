import random


def spele_quiz(jautajumi, vards):
    punkti = 0
    pec_kartas = 0
    skaits = min(5, len(jautajumi))

    for j in random.sample(jautajumi, skaits):
        print(j["teksts"])
        for nr, variants in enumerate(j["varianti"], 1):
            print(f"  {nr}. {variants}")

        try:
            atbilde = int(input("Atbilde: ")) - 1
        except ValueError:
            atbilde = -1

        if atbilde == j["pareizais"]:
            print("Pareizi!")
            punkti += 1
            pec_kartas += 1
            if pec_kartas == 3:
                print("3 pareizi pēc kārtas - +3 bonusa punkti!")
                punkti += 3
        else:
            print("Nepareizi.")
            pec_kartas = 0

    print(f"\n{vards}, tu ieguvi {punkti} punktus.")
    return punkti
