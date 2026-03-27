try:
    with open("notes.txt", "r") as f:
        notes = [int(ligne.strip()) for ligne in f]

    print("Toutes les notes :", notes)
    moyenne = sum(notes) / len(notes)
    print("Moyenne :", moyenne)

except FileNotFoundError:
    print("Erreur : le fichier notes.txt est introuvable.")
