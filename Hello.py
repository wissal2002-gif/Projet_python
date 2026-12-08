#prenom=input("Saisir ton nom ")
#print(F"Bonjour,{prenom}!")
#aire et périmètre d'un rectangle  
#L=int(input("Saisir la longueur du rectangle "))
#l=int(input("Saisir la largeur du rectangle "))
#aire=L*l
#perimetre=(L+l)*2
#print(F"L'aire du rectangle est {aire} et le périmètre est {perimetre}")
#C=float(input("Saisir une degre de Celsius "))
#F=C* 9/5 +32
#print(F"{C} degre Celsius est égale à {F} degre Fahrenheit")
#montant_addtion=float(input("Saisir le montant de l'addition "))
#pourcentage=float(input("Saisir le pourcentage du service "))
#montant_service=montant_addtion*pourcentage/100 
#print(F"Le montant du service est {montant_service} et le montant total est {montant_addtion+montant_service}")
#poids=float(input("Saisir votre poids en kg"))
#taille=float(input("Saisir votre taille en mètre "))
###IMC=poids/(taille*taille)
#print(F"Votre IMC est {IMC}")
#x1=int(input("Saisir la valeur de x1 "))
#y1=int(input("Saisir la valeur de y1 "))
#print(F"la somme de ces deux nombre est {x1+y1}")
#print(F"la différence de ces deux nombre est {x1-y1}")
#print(F"le produit de ces deux nombre est {x1*y1}")
#if y1!=0:
 #   print(F"le quotient de ces deux nombre est {x1/y1}")#
#age=int(input("Saisir votre age "))
#if age < 18:
    #print("Vous êtes mineur")
#else:
#    print("Vous êtes majeur")
Nbr1=int(input("Saisir le premier nombre "))
Nbr2=int(input("Saisir le deuxième nombre "))   
Nbr3=int(input("Saisir le troisième nombre "))
if Nbr1>Nbr2 and Nbr1>Nbr3:
    print(F"Le plus grand nombre est {Nbr1}")   
elif Nbr2>Nbr1 and Nbr2>Nbr3:
    print(F"Le plus grand nombre est {Nbr2}")
else:
    print(F"Le plus grand nombre est {Nbr3}")
  
nbr=int(input("Saisir un nombre "))
if nbr%2==0:
    print(F"{nbr} est un nombre pair")  
else:
    print(F"{nbr} est un nombre impair")
anne=int(input("Saisir une année "))
if anne%4==0 and anne%100!=0 or anne%400==0:
    print(F"{anne} est une année bissextile")
age=int(input("Saisir votre age "))
if age < 12:
    tarif=5
    print(F"le tarif esr {tarif} euros")
elif age >= 12 and age < 64:
    tarif=10
    print(F"le tarif esr {tarif} euros")
else:
    tarif=15
    print(F"le tarif esr {tarif} euros")

