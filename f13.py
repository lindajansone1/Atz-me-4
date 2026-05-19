import math

def f13():
    # Aprēķina tan(x) ar x kā grādiem
    # Piemēri: tan(0°)=0, tan(45°)=1, tan(30°)=0.577...
    x = float(input("Ievadiet lenķi(grādos): "))
    print(f"Skaitļa {x} tangenss ir: {math.tan(math.radians(x))}")