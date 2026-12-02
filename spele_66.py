import random


def spele_quiz(jautajumi, vards):
    punkti = 0
    skaits = min(5, len(jautajumi))

    for j in random.sample(jautajumi, skaits):
        print()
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
        else:
            print("Nepareizi.")

    print(f"\n{vards}, tu ieguvi {punkti} no {skaits} punktiem.")
    return punkti

