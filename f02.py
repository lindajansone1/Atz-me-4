import math

def f02():

    # Kāpināšana x pakāpē y (x^y)
    # Piemēri: 2^3=8, 5^2=25, 10^3=1000

    x = float(input("Ievadiet skaitli: "))
    y = float(input("Ievadiet pakāpi: "))
    print(f"Skaitlis {x} pakāpē {y} ir: {math.pow(x, y)}")