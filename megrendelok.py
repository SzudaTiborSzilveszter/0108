from Rendeles import Rendeles

def beolvas():
    rendelesek=[]
    f=open("megrendelok.txt", "r", encoding="UTF-8")
    f.readline()
    sorok = f.readlines()
    f.close()
    for i in range(len(sorok)):
        soradatok = sorok[i].strip().split("$")
        rendeles = Rendeles(soradatok[0],soradatok[1],soradatok[2])
        rendelesek.append(rendeles)
    return rendelesek

def megrendelesek(rendelesek):
    print(f"\tA rendelések száma: {len(rendelesek)}.")

def tipus(rendelesek):
    cv=0
    krumpli=0
    while cv<len(rendelesek):
        if rendelesek[cv].email =="krumplifej@citromail.hu":
            krumpli+=1
        cv+=1
    print(f"\tA „krumplifej@citromail.hu”  típushoz tartozó megrendelések összes mennyisége: {krumpli}")

def legnagyobb(rendelesek):
    cv=1
    legnagyobb=0
    while cv<len(rendelesek):
        if rendelesek[cv].szam>legnagyobb:
            legnagyobb=rendelesek[cv].szam
            felhasznalo=rendelesek[cv].email
        cv+=1
    print(f"\tA legnagyobb mennyiségű rendelési tételhez tartozó email-cim: {felhasznalo}")