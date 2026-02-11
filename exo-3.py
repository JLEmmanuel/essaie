print("=== III : Le Juste Prix ===")
print("Devinez le nombre secret entre 1 et 100 !\n")

nombre_secret = 42
tentatives = 0

while True:
    reponse = input("Entrez votre proposition : ")
    try:
        nombre_devine = int(reponse)
    except ValueError:
        print("Erreur : Veuillez entrer un nombre entier valide !\n")
        continue
    if nombre_devine < 1 or nombre_devine > 100:
        print("Attention : Le nombre doit être entre 1 et 100 !\n")
        continue
    tentatives += 1
    if nombre_devine < nombre_secret:
        print("C'est plus !\n")
    elif nombre_devine > nombre_secret:
        print("C'est moins !\n")
    else:
        print(f"Bravo ! Vous avez trouvé en {tentatives} tentative(s) !")
        break

print("\nMerci d'avoir joué !")