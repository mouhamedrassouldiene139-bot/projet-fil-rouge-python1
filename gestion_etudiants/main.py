FILIERES = ("GELO", "SRT", "DevWeb")


def afficher_filieres():
    print("Filières disponibles :", ", ".join(FILIERES))
    print("Nombre de filières :", len(FILIERES))


def rechercher_etudiant(etudiants, matricule):
    """Retourne le dictionnaire de l'étudiant, ou None s'il n'existe pas."""
    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            return etudiant
    return None


def ajouter_etudiant(etudiants):
    matricule = input("Matricule : ").strip().upper()
    nom = input("Nom : ").strip().upper()
    prenom = input("Prénom : ").strip().title()
    age_saisi = input("Age : ").strip()
    filiere = input("Filière : ").strip()

    if matricule == "" or nom == "" or prenom == "" or filiere == "":
        print("Erreur : tous les champs sont obligatoires.")
    elif not age_saisi.isdecimal():
        print("Erreur : l'âge doit être un nombre entier.")
    elif int(age_saisi) < 16:
        print("Erreur : l'étudiant doit avoir au moins 16 ans.")
    elif rechercher_etudiant(etudiants, matricule):
        print("Erreur : ce matricule existe déjà.")
    elif filiere not in FILIERES:
        print("Erreur : filière inconnue. Choix possibles :", FILIERES)
    else:
        etudiant = {"matricule": matricule, "nom": nom, "prenom": prenom,
                    "age": int(age_saisi), "filiere": filiere}
        etudiants.append(etudiant)
        print("Étudiant enregistré avec succès.")
        afficher_etudiant(etudiant)


def afficher_etudiant(e):
    print(f"{e['matricule']} | {e['prenom']} {e['nom']} | {e['age']} ans | {e['filiere']}")


def afficher_etudiants(etudiants):
    if len(etudiants) == 0:
        print("Aucun étudiant enregistré.")
    for i in range(len(etudiants)):
        print(f"[{i}] ", end="")
        afficher_etudiant(etudiants[i])
    print("Nombre total d'étudiants :", len(etudiants))


def menu_recherche(etudiants):
    print("a. Par matricule")
    print("b. Par indice")
    print("c. Vérifier l'appartenance à la liste")
    print("d. Trier les étudiants")
    option = input("Votre option : ").strip().lower()

    if option == "a" or option == "c":
        matricule = input("Matricule : ").strip().upper()
        trouve = rechercher_etudiant(etudiants, matricule)
        if option == "c":
            if trouve in etudiants:
                print("Cet étudiant appartient à la liste.")
            else:
                print("Cet étudiant n'appartient pas à la liste.")
        elif trouve:
            afficher_etudiant(trouve)
        else:
            print("Étudiant introuvable.")
    elif option == "b":
        saisie = input("Indice : ").strip()
        if saisie.isdecimal() and int(saisie) < len(etudiants):
            afficher_etudiant(etudiants[int(saisie)])
        else:
            print("Indice invalide.")
    elif option == "d":
        critere = input("Critère (matricule, nom, prenom, age, filiere) : ").strip().lower()
        if critere in ("matricule", "nom", "prenom", "age", "filiere"):
            etudiants.sort(key=lambda e: e[critere])
            afficher_etudiants(etudiants)
        else:
            print("Critère invalide.")
    else:
        print("Option invalide.")


MATIERES = ("Python", "Mathématiques", "Anglais")

# Question 16 : fonction lambda pour la moyenne de trois notes
moyenne_trois_notes = lambda a, b, c: (a + b + c) / 3
print("Test lambda :", moyenne_trois_notes(15, 12, 16))


def calculer_moyenne(etudiant):
    n = etudiant["notes"]
    return moyenne_trois_notes(n["Python"], n["Mathématiques"], n["Anglais"])


def saisir_note(matiere):
    """Redemande la note tant qu'elle n'est pas un nombre entre 0 et 20."""
    while True:
        saisie = input(f"Note de {matiere} : ").strip().replace(",", ".")
        if saisie.replace(".", "", 1).isdecimal() and float(saisie) <= 20:
            return float(saisie)
        print("Erreur : la note doit être comprise entre 0 et 20.")


def saisir_notes(etudiants):
    matricule = input("Matricule : ").strip().upper()
    etudiant = rechercher_etudiant(etudiants, matricule)
    if etudiant is None:
        print("Étudiant introuvable.")
        return
    notes = {}
    for matiere in MATIERES:
        notes[matiere] = saisir_note(matiere)
    etudiant["notes"] = notes
    print(f"Notes enregistrées. Moyenne : {calculer_moyenne(etudiant):.2f}")


def generer_bulletin(etudiants):
    matricule = input("Matricule : ").strip().upper()
    etudiant = rechercher_etudiant(etudiants, matricule)
    if etudiant is None:
        print("Étudiant introuvable.")
        return
    if "notes" not in etudiant:
        print("Aucune note enregistrée pour cet étudiant.")
        return

    moyenne = calculer_moyenne(etudiant)
    decision = "ADMIS" if moyenne >= 10 else "AJOURNÉ"

    print("=" * 34)
    print("        BULLETIN DE NOTES")
    print("=" * 34)
    print("Matricule :", etudiant["matricule"])
    print("Nom       :", etudiant["nom"])
    print("Prénom    :", etudiant["prenom"])
    print()
    print(f"{'Matières':<24}Notes")
    print("-" * 34)
    for matiere, note in etudiant["notes"].items():
        print(f"{matiere:<24}{note:g}")
    print("-" * 34)
    print(f"{'Moyenne générale':<24}{moyenne:.2f}")
    print()
    print("Décision :", decision)
    print("=" * 34)


def statistiques_classe(etudiants):
    moyennes = []
    admis = 0
    excellents = []
    for e in etudiants:
        if "notes" in e:
            moyenne = calculer_moyenne(e)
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
        print()
        print(f"Moyenne de la classe : {sum(moyennes) / len(moyennes):.2f}")
        print(f"Meilleure moyenne    : {max(moyennes):.2f}")
        print(f"Plus faible moyenne  : {min(moyennes):.2f}")
        print()
        print("Étudiants ayant une moyenne >= 15 :")
        for ligne in excellents:
            print(ligne)
    print("=" * 34)


def afficher_menu():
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


def main():
    etudiants = []
    afficher_filieres()
    choix = ""
    while choix != "7":
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "1":
            ajouter_etudiant(etudiants)
        elif choix == "2":
            afficher_etudiants(etudiants)
        elif choix == "3":
            menu_recherche(etudiants)
        elif choix == "4":
            saisir_notes(etudiants)
        elif choix == "5":
            generer_bulletin(etudiants)
        elif choix == "6":
            statistiques_classe(etudiants)
        elif choix == "7":
            print("Au revoir !")
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()
