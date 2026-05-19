

"""

Funkcijas:
1. sqrt() - kvadrātsakne (sqrt(9)=3)
2. pow(x,y) - kāpināšana (pow(2,3)=8)
3. floor() - noapaļo uz leju (floor(3.7)=3)
4. ceil() - noapaļo uz augšu (ceil(3.2)=4)
5. trunc() - noņem decimāles (trunc(3.9)=3)
6. factorial() - faktoriāls (5!=120)
7. gcd(a,b) - lielākais kopīgais dalītājs (gcd(48,18)=6)
8. log(x,base) - logaritms (log(8,2)=3)
9. log2() - logaritms bāzē 2 (log2(8)=3)
10. log10() - logaritms bāzē 10 (log10(100)=2)
11. sin() - sinuss (sin(90°)=1)
12. cos() - kosinuss (cos(0°)=1)
13. tan() - tangenss (tan(45°)=1)
14. hypot() - Pitagora teorēma (hypot(3,4)=5)
15. isnan() - pārbauda vai ir NaN

Programma dinamiski ielāde atbilstošo f0X.py moduli pēc izvēles
"""

# Galvenais programas cikls, izprintē funkciju sarakstu un izpilda atlasīto funkciju no atbilstošā faila
while True:

    # Saraksts ar funkcijām un failiem kurās tās atrodas
    funkcijas = {
        1:  "f01.py",
        2:  "f02.py",
        3:  "f03.py",
        4:  "f04.py",
        5:  "f05.py",
        6:  "f06.py",
        7:  "f07.py",
        8:  "f08.py",
        9:  "f09.py",
        10: "f10.py",
        11: "f11.py",
        12: "f12.py",
        13: "f13.py",
        14: "f14.py",
        15: "f15.py"
    }

    # Izprintē funkciju sarakstu, kā arī 0, kas beidz programmu
    print("1 - Sakne ( sqrt() )"
          "\n2 - Pakāpe ( pow() )"
          "\n3 - Noapaļošana uz leju ( floor() )"
          "\n4 - Noapaļošana uz augšu ( ceil() )"
          "\n5 - Skaitļu aiz komata noņemšana ( trunc() )"
          "\n6 - Faktoriāls ( factorial() )"
          "\n7 - Lielākais kopīgais dalītājs ( gcd() )"
          "\n8 - Logaritms ( log() )"
          "\n9 - Logaritms ar bāzi 2 ( log2() )"
          "\n10 - Logaritms ar bāzi 10 ( log10() )"
          "\n11 - Sinuss ( sin() )"
          "\n12 - Kosinuss ( cos() )"
          "\n13 - Tangenss ( tan() )"
          "\n14 - Hipotenūza ( hypot() )"
          "\n15 - Parbauda vai dotā vērtība ir NaN ( isnan() )"
          "\n0 - Beigt")
    
    # Nolasa lietotāja izvēli 
    c = input("Izvēlieties funkciju(1 - 15): ")

    # Parbauda vai ievadītā vērtība ir skaitlis, ja nav, tad prasa atkārtoti ievadīt skaitli
    try:
        c = int(c)
    except ValueError:
        print("Lūdzu ievadiet skaitli!")
        continue

    if c == 0:
        break

    # Pārbauda vai dotais skaitlis ir funkciju sarakstā, ja ir, tad ielādē atbilstošo failu un izpilda faila funkciju
    if c in funkcijas:
        # Ielāde failu dinamski, piemēram, f01, f02, f06, u.t.t.
        module = __import__(f'f{c:02d}')
        # Iegūst funkciju no ielādētā faila(katram failam funkcija ir tāda paša kā faila nosaukums)
        func = getattr(module, f'f{c:02d}')
        # Izpilda funkciju 
        func()
    
    # Dod iespēju turpināt vai beigt programmu, ja lietotājs neko neievada, automātiski turpina programmu
    print()
    c2 = input("Vai vēlies turpināt? (Y/n): ")
    if c2.lower() == 'n':
        break
    elif c2 == '' or c2.lower() == 'y':
        continue