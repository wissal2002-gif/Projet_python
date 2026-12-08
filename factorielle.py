
from math import factorial


while range(6):
    try:
        n = int(input("Entrer un nombre : "))
    except ValueError:
        print("Ce n'est pas un nombre entier, réessaie.")
        continue
    print(f"le factorial de {n} est {factorial(n)}")
   
        
    