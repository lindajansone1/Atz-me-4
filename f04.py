import math

def f04():
    # Noapaļo skaitli uz tuvāko, lielāko veselo skaitli(noapaļo uz augšu)
    # Piemēri: ceil(3.2)=4, ceil(3.9)=4, ceil(-2.8)=-2


    x = float(input("Ievadiet skaitli: "))
    print(f"Skaitlis {x} noapaļots uz augšu ir: {math.ceil(x)}")