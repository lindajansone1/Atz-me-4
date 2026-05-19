import math

def f12():
    # Aprēķina cos(x) ar x kā grādiem
    # Piemēri: cos(0°)=1, cos(90°)=0, cos(180°)=-1, cos(60°)=0.5
    x = float(input("Ievadiet lenķi(grādos): "))
    print(f"Skaitļa {x} kosinuss ir: {math.cos(math.radians(x))}")