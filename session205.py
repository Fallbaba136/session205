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
	racine = math.sqrt(x)
	if x > 1:
		while racine > 2:
			
			result = x % (racine - 1)
			
			if X == 2:
				break
			if rst != 0 or result != 0:
				return True
			elif rst == 0 or result == 0:
				return False
			
			for i in range(x):
				if i != 0:
					result = x % i

def main():
	valeur = 2
	#nmr1 = int(input("Entrez le premier nombre: "))
	#nmr2 = int(input("Entrez le deuxieme nombre: "))
	#resultat = signe_produit(nmr1, nmr2)
	#print("resultat scalaire: ", resultat)
	#fall = est_positif(valeur)
	#print("fall est elle positif : ", fall)

	print(est_premier(valeur))

main()
