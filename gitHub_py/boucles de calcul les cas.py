#on utilisons les boucles pour determiner tout les cas possibles d'obtenir un nombre n sans repition et avec 3 chiffres differnts
n=int(input("donner le nombre d'experience")) 
for i in range(1, 10):
    for j in range(i, 10):
        for k in range(j, 10):
            if i + j + k == n:
                print(f"On a le cas de {i}, {j}, {k}")
                