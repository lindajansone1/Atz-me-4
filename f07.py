import math

def f07():
    # Atrod lielāko kopīgo dalītāju(lielāko skaitli, kas pilnībā dala abus skaitļus)
    # Piemēri: gcd(48,18)=6, gcd(100,50)=50, gcd(12,8)=4

    x = int(input("Ievadiet pirmo skaitli: "))
    y = int(input("Ievadiet otro skaitli: "))
    print(f"Skaitļu {x} un {y} lielākais kopīgais dalītājs ir: {math.gcd(x, y)}")