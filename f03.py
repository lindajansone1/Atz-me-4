import math

def f03():
    # Noapaļo skaitli uz tuvāko, mazāko veselo skaitli(noapaļo uz leju)
    # Piemēri: floor(3.7)=3, floor(3.2)=3, floor(-2.3)=-3

    x = float(input("Ievadiet skaitli: "))
    print(f"Skaitlis {x} noapaļots uz leju ir: {math.floor(x)}")