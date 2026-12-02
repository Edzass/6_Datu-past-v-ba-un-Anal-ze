
import sys
 
from data_66 import ielade_jautajumus
from spele_66 import spele_quiz
from highscore_66 import saglaba, top, statistika
 
sys.stdout.reconfigure(encoding="utf-8")
 
jautajumi = ielade_jautajumus()
print(f"Ielādēti {len(jautajumi)} jautājumi.")
 
vards = input("Tavs vārds: ")
punkti = spele_quiz(jautajumi, vards)
saglaba(vards, punkti)
 
top()
statistika()
 