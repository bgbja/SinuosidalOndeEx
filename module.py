import numpy as np

def onde(x_max,Amplitude,LongueurOnde,dx=1): #on a défini la fonction y(x)
    i = int(x_max//dx)+1 #nombre de points dans le tableau (+1) pour être sur de tous les avoirs
    print(i)
    y = np.zeros(i) #création du tableau qui va prendre toutes les valeurs
    k = 0 #valeur d'incremantation de dx
    h = 0
    while h <  i:
        y[h] = Amplitude * np.sin(((2 * np.pi)/LongueurOnde) * (k)) #formule de l'onde spatial
        k = k+dx
        h += 1
    return y

def verification(y,Amplitude,dx): #fonction de verification
    taille = len(y) #taille du tableau
    z = np.zeros(taille) #tableau pour les valeurs qui ne sont pas vérifier
    k = 0 #valeur d'incremantation de dx
    for i in range(0,taille):
        if abs(y[i]) > 0.95*Amplitude:
            z[i] = k #calculer la valeur en x si la condition .2 n'est pas respectée et la mettre dans le tableau
            k += dx    
        else:
            z[i] = 0 #étant donné qu'il n'y a pas de déphasage, la fonction sinus vaudra toujour 0 en 0
            k+=dx
    
    return z
