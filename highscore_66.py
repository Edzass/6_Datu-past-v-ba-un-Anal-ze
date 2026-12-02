def saglaba(vards, punkti, fails="66_highscore.csv"):
    with open(fails, "a", encoding="utf-8") as f:
        f.write(f"{vards},{punkti}\n")


def top(fails="66_highscore.csv"):
    rezultati = []
    try:
        with open(fails, "r", encoding="utf-8") as f:
            for rinda in f:
                dalas = rinda.strip().split(",")
                if len(dalas) == 2:
                    rezultati.append((dalas[0], int(dalas[1])))
    except FileNotFoundError:
        pass

    rezultati.sort(key=lambda x: x[1], reverse=True)

    print("\n- TOP 5 -")
    for vieta, (vards, punkti) in enumerate(rezultati[:5], 1):
        print(f"{vieta}. {vards} - {punkti}")


def statistika(fails="66_highscore.csv"):
    punkti = []
    try:
        with open(fails, "r", encoding="utf-8") as f:
            for rinda in f:
                dalas = rinda.strip().split(",")
                if len(dalas) == 2:
                    punkti.append(int(dalas[1]))
    except FileNotFoundError:
        pass

    if len(punkti) > 0:
        print("\n- STATISTIKA -")
        print(f"Spēļu skaits: {len(punkti)}")
        print(f"Vidējais punktu skaits: {sum(punkti) / len(punkti):.1f}")
        print(f"Labākais rezultāts: {max(punkti)}")


        