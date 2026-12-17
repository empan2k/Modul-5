import os
import subprocess
import random
subprocess.run('cls' if os.name == 'nt' else 'clear', shell=True)


tal = input("Skriv ett tal: ")

while tal.isdigit() == False:
    print("Du får bara skriv siffror")
    tal = input("Försök en gång till: ")


print("tack")

ord = input("Skriv ett ord: ")
print(ord[0])

if len(ord) > 10:
    ord = ord[:10] + "..."

print(ord)  

namn = input("Skriv ditt namn: ")

if namn.isalpha():
    print(namn.upper())
else:
     print("Du får bara skriva bokstäver")


hemligt_tal = random.randint(1, 13)

print("Gissa ett tal mellan 1 och 13 och tryck q om du vill avsluta")

gissning = input("Skriv din gissning: ")

while gissning.lower() != "q": 

    if gissning.isdigit():
        tal = int(gissning)

        if tal == hemligt_tal:
            print("rätt gissat")
            break
            

        elif tal < hemligt_tal:
            print("för lågt")
        else:
            print("för högt")

    else:   
        print("skriv ett tal eller skriv q")

    gissning = input("försök igen: ")


print("spelet avslutades")



     