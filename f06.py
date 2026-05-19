import math
def f06():
    # Aprēķina faktoriālu(Sareizina doto skaitli ar katru iepriekšējo skaitli līdz 1) 
    # Piemēri: 5! = 120, 4! = 24, 3! = 6
    
    x = int(input("Ievadi skaitli: "))
    print(f"Skaitļa {x} faktoriāls ir: {math.factorial(x)}")