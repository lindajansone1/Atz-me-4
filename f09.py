import math

def f09():
    # Atrod logaritmu ar bāzi 2(aprēķina ar kādu skaitli jākāpina skaitli 2, lai iegūtu doto skaitli)
    # Piemēri: log2(8)=3, log2(16)=4, log2(1024)=10

    x = float(input("Ievadiet skaitli: "))
    print(f"Skaitļa {x} logaritms ar bāzi 2 ir: {math.log2(x)}")
