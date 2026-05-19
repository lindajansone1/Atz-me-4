import math

def f15():
    # Parbauda vai dotā vērtība ir NaN(Not a Number)
    # Piemēri: 8.5 nav NaN, float('nan') ir NaN
    
    x = float(input("Ievadiet skaitli: "))
    if math.isnan(x):
        print("Skaitlis ir NaN (Not a Number)")
    else:
        print(f"Skaitlis {x} nav NaN (Not a Number)")