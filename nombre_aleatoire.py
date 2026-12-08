import random

random_number = random.randint(1, 10)


essais = 0
while True:
    try:
        nbr = int(input("Entrer un nombre : "))
    except ValueError:
        print("Ce n'est pas un nombre entier, réessaie.")
        continue

    essais += 1
    if nbr > random_number:
        print("Le nombre est plus petit")
    elif nbr < random_number:
        print("Le nombre est plus grand")
    else:
        print("Bravo vous avez trouvé le nombre")
        break

print("Vous avez trouvé le nombre en", essais, "essais")