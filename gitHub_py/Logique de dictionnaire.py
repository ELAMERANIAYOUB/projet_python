def tri_selection_recursive(L,a):
    L=L[a:]
    temp=0
    for j in range  (len(L)):
        if L[a]<L[j]:
            temp=L[a]
            L[a]=L[j]
            L[j]=temp
    return (tri_selection_recursive(L,a+1))

l=[16,9,3,0,5,8,3]
print(tri_selection_recursive(l,0))
    

            

