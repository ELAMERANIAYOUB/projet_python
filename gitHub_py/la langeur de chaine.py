#cette code est spicialiste de calculer le nombre des mots distincts dans un phrase ou paragraphe ...
ch=input("donner votre text    ")
n=0
l=[]
for i in range(len(ch)):
    if ch[i]==" ":
        n+=1
print(f"le nombre des mots est: {n+1} ")
for i in range (len(ch)):
   while(ch[i]!=" " and ch[i]!='\0'):
       l.append(ch[i])
for i in range (len(ch)-1):
    if ch[i]!=ch[i+1]:
        n+=1
print("Le nombre des mots distincts est ",n)

