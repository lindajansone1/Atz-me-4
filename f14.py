import math

def f14():
    # Aprēķina taisnsturī trijstūra hipotenūzu, izmantojot katetes x un y
    # Piemēri: hipotenuza(3,4)=5
    x = float(input("Ievadiet pirmo kateti: "))
    y = float(input("Ievadiet otro kateti: "))
    print(f"Trijstūra hipotenuza ir: {math.hypot(x, y)}")