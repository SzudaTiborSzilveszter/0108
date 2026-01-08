def adatbekeres():
    email1=input("\tEmail cím: ")
    email2=input("\tEmail cím még egyszer: ")
    jelszo=input("\tJelszó: ")
    while email1 != email2 or jelszo =="" or len(jelszo) <6:
        if email1 != email2:
            print("\tSikertelen bejelentkezés (email címek nem egyeznek).")
        elif jelszo == "":
            print("\tSikertelen bejelentkezés (üres jelszó).")
        elif len(jelszo) < 6:
            print("\tSikertelen bejelentkezés (kevés karakter)")
        email1=input("\tEmail cím: ")
        email2=input("\tEmail cím még egyszer: ")
        jelszo=input("\tJelszó: ")
    print("2/C:")
    print(f"\tSikeres bejelentkezés {email1}!")