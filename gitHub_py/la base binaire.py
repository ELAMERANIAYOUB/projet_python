#Cette code est un code de transversé un nombre décimale à la base binaire 
a=0
bin=""
while a%2==1 :
    a=int(input("donner un nombre paire "))
    div=a
    if a==0 :
        print(f"le code binaire de {a} est {0} ")
    else :
        while div//2 != 0 :
            r=div%2
            div=div//2
            bin=str(r)+bin
print(f"la conversion de {div} est {bin}")


