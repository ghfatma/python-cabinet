from pickle import dump,load
from numpy import array
date=dict(
    j=int,m=int,a=int)
patient=dict(
    nd=str,np=str,d=date)
t=array([patient]*100)
def remplirf(f):
    rep="O"
    while rep=="O":
        p=dict()
        dn=dict()
        p["nd"]=input("Numéro de dossier=")
        p["np"]=input("Nom et prénom=")
        dn["j"]=int(input("Jour="))
        dn["m"]=int(input("Mois="))
        dn["a"]=int(input("Année="))
        p["d"]=dn
        dump(p,f)
        rep=input("Ajouter (O/N) ?")
        while not rep in ["O", "N"]:
            rep=input("Ajouter (O/N) ?")
    f.close()
    
    
    
def nombrepat(f):
    f=open("liste.bin","rb")
    n=0
    finf=False
    while (finf==False):
        try:
            p=load(f)
            n=n+1
        except:
            finf=True
    f.close()
    return (n)


def recherchepat(f,n):
    f=open("liste.bin","rb")
    num=input("donner le dossier a chercher")
    i=0
    p=load(f)
    while (i<=n-1) and (p["nd"]!=num):
        i=i+1
        p=load(f)
    if p["nd"]==num:
        print(p["nd"]," ",p["np"]," ",p["d"]["j"],"/",p["d"]["m"],"/",p["d"]["a"])
    else:
        print("patient inexistant")
    f.close()

    
    
def fichtab(f,n,t):
    f=open("liste.bin","rb")
    for i in range(n):
        t[i]=load(f)
    f.close()

def tabfich(f,n,t):
    f=open("liste.bin","wb")
    for i in range(n):
        dump(t[i],f)
    f.close()
    
    
    
    
def tri(f,n):
    fichtab(f,n,t)
    triinsertion(n,t)
    tabfich(f,n,t)



def triinsertion(n,t):
    for i in range (1,n):
        temp=t[i]
        p=i-1
        while (p>=0) and (t[p]["np"]>temp["np"]):
            t[p+1]=t[p]
            p=p-1
        t[p+1]=temp  

def afficherf(f,n):
    f=open("liste.bin","rb")
    for i in range(n):
        p=load(f)
        print(p["nd"]," ",p["np"]," ",p["d"]["j"],"/",p["d"]["m"],"/",p["d"]["a"],"\n")
    f.close()


#programme principal
f=open("liste.bin","wb")
remplirf(f)
n=nombrepat(f)
recherchepat(f,n)
tri(f,n)
afficherf(f,n)