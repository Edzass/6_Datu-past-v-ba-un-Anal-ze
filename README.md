# Quiz spēle

Iepriekš sagatavotie jautājumi tiek nolasīti no JSON faila, rezultāti tiek saglabāti CSV failā, un spēles beigās tiek parādīts TOP 5 un rezultātu statistika.

## Palaišana

Nepieciešams Python biblotēka. 

1. Atver termināli projekta mapē.
2. Palaid python 66.py failu
3. Ievadi savu vārdu.
4. Atbildi uz jautājumiem, ierakstot atbildes numuru (1, 2 vai 3) un nospied Enter.

## Punkti

- Par katru pareizu atbildi tiek piešķirts: 1 punkts.
- Ja 3 jautājumos pēc kārtas atbildi pareizi: +3 bonusa punkti. (Nepareiza atbilde sēriju sāk no jauna.)
- Maksimālais punktu skaits vienā spēlē: 8.

## Faili

- 66.py – galvenais fails, kas savieno visu
- data_66.py – nolasa jautājumus no JSON
- spele_66.py – uzdod jautājumus lietotājam un skaita punktus
- highscore_66.py – saglabā rezultātu, parāda TOP 5 un statistiku
- 66_jautajumi.json – jautājumi
- 66_highscore.csv – rezultātu apkopojums






# 6_Datu pastāvība un Analīze

# 6.1 stunda
w pārraksta failu ; a pievieno datus faila beigās ; r lasa failu.

indent=4 nodrošina, ka JSON failā dati tiek attēloti ar atkāpēm.



