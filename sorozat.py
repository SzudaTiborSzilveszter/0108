import random

def sorsolas():
    cv = 0
    lista=[]
    while cv < 5:
        szam=random.randint(1,10)
        lista.append(szam)
        if cv == 0:
            print(f"\t{szam}",end="!")
        elif cv == 4:
            print(f"{szam}")
        else:
            print(f"{szam}",end="!")
        cv+=1
    return lista

def nagyobb(lista):
    cv=1
    nagy=0
    while cv < len(lista):
        if lista[cv] > lista[cv-1]:
            nagy+=1
        cv+=1
    return nagy

def konzol_kiir(nagy):
    print(f"\t Nagyobb számok száma: {nagy}")

def fajlba_ir(nagy):
    f=open("vegeredmeny.txt", "w", encoding="UTF-8")
    f.write(f"II/F:\n\tNagyobb számok száma: {nagy}")