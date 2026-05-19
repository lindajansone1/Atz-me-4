import math

def f11():
    # Aprēķina sin(x) grādos(math.radians() maina dotos grādus uz radiāniem, jo sin() piedēās radiānus)
    # Piemēri: sin(0°)=0, sin(90°)=1, sin(180°)=0, sin(45°)=0.707...

    x = float(input("Ievadiet lenķi(grādos): "))
    print(f"Skaitļa {x} sinuss ir: {math.sin(math.radians(x))}")