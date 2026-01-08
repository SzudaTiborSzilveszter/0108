import regisztracio
import sorozat
import megrendelok

print("I/A,B:")
regisztracio.adatbekeres()
print("II/A,B,C:")
lista=sorozat.sorsolas()
print("II/D,E:")
nagy=sorozat.nagyobb(lista)
sorozat.konzol_kiir(nagy)
sorozat.fajlba_ir(nagy)
print("III/A,B:")
rendelesek=megrendelok.beolvas()
megrendelok.megrendelesek(rendelesek)
print("III/C:")
megrendelok.tipus(rendelesek)
print("III/D:")
megrendelok.legnagyobb(rendelesek)