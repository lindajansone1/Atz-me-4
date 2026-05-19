import math

def f05():
    # Noņem skaitļus aiz komata, atgriež tikai veselo doto skaitļa daļu
    # Piemēri: trunc(3.9)=3, trunc(5.1)=5, trunc(-2.9)=-2
    
    x = float(input("Ievadiet skaitli: "))
    print(f"Skaitlis {x} bez skaitļiem aiz komata ir: {math.trunc(x)}")