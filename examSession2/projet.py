import random
import math
# exercie1
# f est_positif(x):
def est_positif(x):
    if x > 0:
        return True
    else:
        return False
    
# signe_produit
def signe_produit(x, y):
    if x > 0 and y > 0:
        return "positif"
    if x > 0 and y < 0:
        return "negatif"
    if x < 0 and y < 0:
        return "positif"
    if x < 0 and y > 0:
        return "negatif"
    
# Exercices: Nombres premiers jumeaux
# Question
def est_premier(x):
    if x > 2 and x % 2 == 0:
        return False
    if x == 2:
        return True
    
    racine = math.sqrt(x)
    conv = round(racine)
    for i in range(conv):
        if i > 1 and i == racine:
            if x % i == 0:
                return False
    return True
                






def main():
    valeur = 8
    #nmr1 = int(input("Entrez le premier nombre: "))
    #nmr2 = int(input("Entrez le deuxieme nombre: "))
    #resultat = signe_produit(nmr1, nmr2)
    #print("resultat scalaire: ", resultat)
    #fall = est_positif(valeur)
    #print("fall est elle positif : ", fall)

    print(est_premier(valeur))

main()

