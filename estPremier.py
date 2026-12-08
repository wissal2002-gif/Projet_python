def est_premier(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


while True:
    try:
        n = int(input("Entrer un nombre : "))
    except ValueError:
        print("Ce n'est pas un nombre entier, réessaie.")
        continue

    if est_premier(n):
        print(f"{n} est un nombre premier")
        break
    else:
        print(f"{n} n'est pas un nombre premier")