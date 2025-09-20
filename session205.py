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
# Question 3
def est_premier(x):
	if x > 2 and x % 2 == 0:
		return False
	if x == 2:
		return True
	
	racine = math.sqrt(x)
	conv = round(racine)
	for i in range(conv):
		if i > 1:
			if x % (i + 1) == 0: 
				return False
	return True
#Question 4







def main():
	liste = []
	dif = []
	nombre = int(input("Saisissez un nombre positif : "))
	if est_premier(nombre) == True:
		print("Est premier")
	else:	
		print("Pas premier")
	for n in range(nombre):
		difference = nombre - n + 1
		if difference < nombre and est_premier(difference) == True:
			liste.append(difference)
	print(" liste inferieur a 11 : ", liste)
	for i in range(len(liste) - 1):
		if liste[i] - liste[i+1] == 2:
			dif.append(liste[i])
			dif.append(liste[i+1])
	print("les couple des jumeaux premier inferieurs à ", nombre, " sont : ")
	for i in range(0, len(dif), 2):
		print(f"({dif[i]}, {dif[i+1]})", end=" ")
		
	
main()
