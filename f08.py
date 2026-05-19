import math

def f08():
    # Atrod logaritmu(aprēķina ar kādu skaitli jākāpina bāzi, lai iegūtu doto skaitli)
    # Piemēri: log(8,2)=3 , log(100,10)=2


    x = float(input("Ievadiet skaitli: "))
    y = float(input("Ievadiet logaritma bāzi: "))
    print(f"Skaitļa {x} logaritms ar bāzi {y} ir: {math.log(x, y)}")