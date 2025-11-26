from numpy import array
from random import randint
t=array([str()]*50)
tr=array([int()]*50)
def nbrcar(t,n,c):
    nb=0
    for i in range(n):
        if t[i]==c:
            nb=nb+1
    return nb



def saisir():
    n=int(input("saisir la taille du tableau"))
    while not 5<=n<=20:
        n=int(input("saisir la taille du tableau"))
    return n

#lecture permet de remplirle tableau t avec n caractere majuscules aleatoir
def lecture(n,t):
    for i in range(n):
        t[i]=chr(randint(ord("A"),ord("Z")))
    

def afficher(n,t):
    for i in range(n):
        print(t[i],end="|")



def tricomptage(n,t):
    for i in range(26):
        tr[i]=nbrcar(t,n,chr(65+i))
    k=0
    for i in range(26):
        if tr[i]!=0:
            for j in range(tr[i]):
                t[k]=chr(65+i)
                k=k+1

    


n=saisir()
lecture(n,t)
afficher(n,t)
print()
tricomptage(n,t)
print()
afficher(n,t)







