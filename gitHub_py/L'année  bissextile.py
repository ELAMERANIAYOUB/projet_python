#Cette code donne la nature d'année
annee=int(input("donner un annee"))
if(annee % 4==0 and annee % 100 !=0 or annee % 400 ==0 ):
    print("l'annee est bissextile")
else :
    print("l'annee n'est pas bissextile")

