# un petit code pour préciser la manier de parole par rapport a votre sexe
prenom=input("donner votre prenom:   ")
n=int(input("donner votre annee de naissance:   "))
G=input("saiser m pour male et f pour femmel:   ")
age=2026-n
G=G.lower()
if(G=="m"):
    if age<10:
        print(f"Bonjour {prenom},tu es age de {age} an.")
    else:
         print(f"Bonjour {prenom},tu es age de {age} ans.")
else :
    if age<10:
        print(f"Bonjour {prenom},tu es agee de {age} an.")
    else:
          print(f"Bonjour {prenom},tu es agee de {age} ans.")
    