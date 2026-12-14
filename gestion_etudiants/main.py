# Tuple des filières existantes
FILIERES = ("GELO", "SRT", "DevWeb")

print("Filières disponibles :")
for f in FILIERES:
    print("-", f)
print("Nombre de filières :", len(FILIERES))

# Liste des étudiants (chaque étudiant est un dictionnaire)
etudiants = []

choix = ""
while choix != "7":
    print("=" * 40)
    print("        GESTION DES ETUDIANTS")
    print("=" * 40)
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")
    print("=" * 40)
    choix = input("Votre choix : ")

    if choix == "1":
        matricule = input("Matricule : ").strip().upper()
        nom = input("Nom : ").strip().upper()
        prenom = input("Prénom : ").strip().title()
        age_saisi = input("Age : ").strip()
        filiere = input("Filière : ").strip()

        existe = False
        for e in etudiants:
            if e["matricule"] == matricule:
                existe = True

        if matricule == "" or nom == "" or prenom == "" or filiere == "":
            print("Erreur : tous les champs sont obligatoires.")
        elif not age_saisi.isdecimal():
            print("Erreur : l'âge doit être un nombre entier.")
        elif int(age_saisi) < 16:
            print("Erreur : l'étudiant doit avoir au moins 16 ans.")
        elif existe:
            print("Erreur : ce matricule existe déjà.")
        elif filiere not in FILIERES:
            print("Erreur : filière inconnue. Choix possibles :", FILIERES)
        else:
            age = int(age_saisi)  # conversion str -> int
            etudiant = {"matricule": matricule, "nom": nom, "prenom": prenom,
                        "age": age, "filiere": filiere}
            etudiants.append(etudiant)
            print("Étudiant enregistré avec succès.")
            print(f"{matricule} | {prenom} {nom} | {age} ans | {filiere}")

    elif choix == "2":
        if len(etudiants) == 0:
            print("Aucun étudiant enregistré.")
        else:
            for i in range(len(etudiants)):
                e = etudiants[i]
                print(f"[{i}] {e['matricule']} | {e['prenom']} {e['nom']} | {e['age']} ans | {e['filiere']}")
        print("Nombre total d'étudiants :", len(etudiants))

    elif choix == "3":
        print("a. Par matricule")
        print("b. Par indice")
        print("c. Vérifier l'appartenance à la liste")
        print("d. Trier les étudiants")
        option = input("Votre option : ").strip().lower()

        if option == "a" or option == "c":
            matricule = input("Matricule : ").strip().upper()
            trouve = {}
            for e in etudiants:
                if e["matricule"] == matricule:
                    trouve = e
            if option == "a":
                if trouve:
                    print(trouve)
                else:
                    print("Étudiant introuvable.")
            else:
                if trouve in etudiants:
                    print("Cet étudiant appartient à la liste.")
                else:
                    print("Cet étudiant n'appartient pas à la liste.")

        elif option == "b":
            saisie = input("Indice : ").strip()
            if saisie.isdecimal() and int(saisie) < len(etudiants):
                print(etudiants[int(saisie)])
            else:
                print("Indice invalide.")

        elif option == "d":
            critere = input("Critère (matricule, nom, prenom, age, filiere) : ").strip().lower()
            if critere in ("matricule", "nom", "prenom", "age", "filiere"):
                etudiants.sort(key=lambda e: e[critere])
                for e in etudiants:
                    print(f"{e['matricule']} | {e['prenom']} {e['nom']} | {e['age']} ans | {e['filiere']}")
            else:
                print("Critère invalide.")
        else:
            print("Option invalide.")

    elif choix == "4":
        matricule = input("Matricule : ").strip().upper()
        trouve = {}
        for e in etudiants:
            if e["matricule"] == matricule:
                trouve = e
        if not trouve:
            print("Étudiant introuvable.")
        else:
            notes = {}
            for matiere in ("Python", "Mathématiques", "Anglais"):
                while True:
                    saisie = input(f"Note de {matiere} : ").strip().replace(",", ".")
                    if saisie.replace(".", "", 1).isdecimal() and float(saisie) <= 20:
                        notes[matiere] = float(saisie)
                        break
                    print("Erreur : la note doit être comprise entre 0 et 20.")
            trouve["notes"] = notes
            moyenne = sum(notes.values()) / len(notes)
            print(f"Notes enregistrées. Moyenne : {moyenne:.2f}")

    elif choix == "5":
        matricule = input("Matricule : ").strip().upper()
        trouve = {}
        for e in etudiants:
            if e["matricule"] == matricule:
                trouve = e
        if not trouve:
            print("Étudiant introuvable.")
        elif "notes" not in trouve:
            print("Aucune note enregistrée pour cet étudiant.")
        else:
            moyenne = sum(trouve["notes"].values()) / len(trouve["notes"])
            print("=" * 34)
            print("        BULLETIN DE NOTES")
            print("=" * 34)
            print("Matricule :", trouve["matricule"])
            print("Nom       :", trouve["nom"])
            print("Prénom    :", trouve["prenom"])
            print()
            print(f"{'Matières':<24}Notes")
            print("-" * 34)
            for matiere, note in trouve["notes"].items():
                print(f"{matiere:<24}{note:g}")
            print("-" * 34)
            print(f"{'Moyenne générale':<24}{moyenne:.2f}")
            print()
            print("Décision :", "ADMIS" if moyenne >= 10 else "AJOURNÉ")
            print("=" * 34)

    elif choix == "6":
        moyennes = []
        admis = 0
        excellents = []
        for e in etudiants:
            if "notes" in e:
                moyenne = sum(e["notes"].values()) / len(e["notes"])
                moyennes.append(moyenne)
                if moyenne >= 10:
                    admis += 1
                if moyenne >= 15:
                    excellents.append(f"- {e['prenom']} {e['nom']} : {moyenne:.2f}")
        print("=" * 34)
        print("     STATISTIQUES DE LA CLASSE")
        print("=" * 34)
        print("Nombre d'étudiants :", len(etudiants))
        print("Étudiants évalués  :", len(moyennes))
        print("Étudiants admis    :", admis)
        print("Étudiants ajournés :", len(moyennes) - admis)
        if moyennes:
            print(f"Moyenne de la classe : {sum(moyennes) / len(moyennes):.2f}")
            print(f"Meilleure moyenne    : {max(moyennes):.2f}")
            print(f"Plus faible moyenne  : {min(moyennes):.2f}")
            print("Étudiants ayant une moyenne >= 15 :")
            for ligne in excellents:
                print(ligne)
        print("=" * 34)

    elif choix == "7":
        print("Au revoir !")

    else:
        print("Choix invalide.")
