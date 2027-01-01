import module as md
import matplotlib.pyplot as plt
import numpy as np
import os #pour pouvoir avoir un terminal plus propre

A = float(input("entrez l'amplitude: "))
x = float(input("entrer x max: "))

while (0 == 0): #boucle infini pour vérifier que L différent de 0
    try:
        L = float(input("entrer la longueur d'onde: "))
        1/L
        break
    except (ZeroDivisionError):
        print("Erreur: la longueur d'onde ne peut pas être nulle.")
        input("veuillez recommencer (appuyer sur enter)...")
        os.system("cls" if os.name == "nt" else "clear") #pour faire en sorte que quand c'est faux ça nettoie le terminal, c'est plus propre. J'ai utilise if os.name ="nt" donc si on est sous windos utiliser cls et sinon si un autre os utiliser clear

dx = float(input("entrer le pas: "))

y = md.onde(x,A,L,dx)

xverif = md.verification(y,A,dx)

for i in range (0,len(xverif)): #pour afficher les positions en x
    if xverif[i] != 0:
        print(f"Amplitude dépasser en {xverif[i]}") #ps pour tester avec les valeurs demander dans l'exercices les mettres quand elles sont demandées dans le programme

x = np.zeros(len(y))
k = 0
for i in range (0,len(y)):
    x[i] = k
    k += dx

plt.plot(x,y)
plt.xlabel("Position (x)")
plt.ylabel("Amplitude")
plt.title("Onde Sinusoidale")
plt.show()
