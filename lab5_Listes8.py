import statistics 
import json 

NOM_FICHIER = "classe_etudiants.json"

def charger_classe():
    try:
        with open(NOM_FICHIER, 'r', encoding='utf-8') as f:
            print(f"Classe chargée depuis {NOM_FICHIER}.")
            return json.load(f)
    except FileNotFoundError:
        print(f"Fichier {NOM_FICHIER} non trouvé. Démarrage avec une classe par défaut.")
        return [
            ["Alice", 28, 15.5],
            ["Bob", 19, 12.0],
            ["Charlie", 22, 16.0],
            ["David", 20, 9.5]
        ]
    except json.JSONDecodeError:
        print(f"Erreur de lecture du fichier {NOM_FICHIER}. Démarrage avec une classe vide.")
        return []

def sauvegarder_classe(classe):
    try:
        with open(NOM_FICHIER, 'w', encoding='utf-8') as f:
            json.dump(classe, f, indent=4)
        print(f"Classe sauvegardée dans {NOM_FICHIER}.")
    except IOError:
        print(f"Erreur lors de l'écriture dans le fichier {NOM_FICHIER}.")

def afficher_classe(classe, resultats=None):
    if not classe:
        print("\nLa classe est vide.")
        return
    liste_a_afficher = resultats if resultats is not None else classe
    
    if not liste_a_afficher:
        print("\nAucun résultat à afficher.")
        return
    W_INDEX = 8
    W_NOM = 20
    W_AGE = 10
    W_NOTE = 10
    print("\nListe des Étudiants")
    header = ("Index".ljust(W_INDEX) + 
              "Nom".ljust(W_NOM) + 
              "Âge (ans)".ljust(W_AGE) + 
              "Note".ljust(W_NOTE))
    print(header)
    print("-" * (W_INDEX + W_NOM + W_AGE + W_NOTE))
    
    if resultats is not None:
        for ligne in liste_a_afficher:
            print(ligne[0].ljust(W_INDEX) + 
                  ligne[1].ljust(W_NOM) + 
                  str(ligne[2]).ljust(W_AGE) + 
                  ligne[3].ljust(W_NOTE))
    else:
        for index, (nom, age, note) in enumerate(liste_a_afficher):
            index_str = str(index + 1)
            age_str = str(age)
            note_str = f"{note:.1f}/20"
            
            print(index_str.ljust(W_INDEX) + 
                  nom.ljust(W_NOM) + 
                  age_str.ljust(W_AGE) + 
                  note_str.ljust(W_NOTE))
    print("-" * (W_INDEX + W_NOM + W_AGE + W_NOTE))


def ajouter_etudiant(classe):
    print("\nAjout d'un Étudiant")
    nom = input("Nom de l'étudiant : ").strip()
    
    try:
        age = int(input("Âge : ").strip())
        note = float(input("Note / 20 : ").strip())

        if age <= 0 or not (0 <= note <= 20):
            print("Saisie invalide : Âge > 0 et Note entre 0 et 20.")
            return

    except ValueError:
        print("Saisie invalide : L'âge doit être un entier et la note un décimal.")
        return

    classe.append([nom, age, note])
    print(f"\nÉtudiant {nom} ajouté.")


def supprimer_etudiant(classe):
    if not classe:
        print("\nLa classe est vide. Rien à supprimer.")
        return

    afficher_classe(classe)

    try:
        index_saisi = input("Entrez l'index de l'étudiant à supprimer : ").strip()
        if not index_saisi.isdigit():
            raise ValueError

        index_reel = int(index_saisi) - 1

        if 0 <= index_reel < len(classe):
            nom_supprime = classe[index_reel][0]
            
            confirmation = input(f"Voulez-vous vraiment supprimer {nom_supprime} ? (o/n) : ").strip().lower()
            
            if confirmation == 'o':
                del classe[index_reel]
                print(f"\nÉtudiant {nom_supprime} supprimé.")
            else:
                print("Action annulée.")
        else:
            print("Index non valide.")

    except ValueError:
        print("Saisie invalide. Veuillez entrer un nombre entier pour l'index.")


def modifier_etudiant(classe):
    if not classe:
        print("\nLa classe est vide.")
        return

    afficher_classe(classe)

    try:
        index_reel = int(input("Entrez l'index de l'étudiant à modifier : ").strip()) - 1

        if not (0 <= index_reel < len(classe)):
            print("Index non valide.")
            return

        etudiant = classe[index_reel]
        print(f"\nModification de l'étudiant {etudiant[0]}...")
        
        nouveau_nom = input(f"Nouveau nom (actuel: {etudiant[0]}, laisser vide pour garder) : ").strip()
        if nouveau_nom:
            etudiant[0] = nouveau_nom

        try:
            nouvel_age_str = input(f"Nouvel âge (actuel: {etudiant[1]}, laisser vide pour garder) : ").strip()
            if nouvel_age_str:
                nouvel_age = int(nouvel_age_str)
                if nouvel_age > 0:
                    etudiant[1] = nouvel_age
                else:
                    print("Âge ignoré (doit être positif).")
        except ValueError:
            print("Âge ignoré (saisie invalide).")

        try:
            nouvelle_note_str = input(f"Nouvelle note (actuel: {etudiant[2]}, laisser vide pour garder) : ").strip()
            if nouvelle_note_str:
                nouvelle_note = float(nouvelle_note_str)
                if 0 <= nouvelle_note <= 20:
                    etudiant[2] = nouvelle_note
                else:
                    print("Note ignorée (doit être entre 0 et 20).")
        except ValueError:
            print("Note ignorée (saisie invalide).")

        print(f"\nÉtudiant {etudiant[0]} mis à jour.")

    except ValueError:
        print("Saisie invalide. Veuillez entrer un nombre entier pour l'index.")


def afficher_statistiques(classe):
    if not classe:
        print("\nPas de données.")
        return

    notes = [e[2] for e in classe]

    meilleure_etudiant = max(classe, key=lambda e: e[2]) 
    pire_etudiant = min(classe, key=lambda e: e[2])

    print("\nStatistiques de la Classe")
    
    moyenne_note = sum(notes) / len(notes)
    
    print(f"Moyenne des notes : {moyenne_note:.2f}/20")
    print(f"Meilleure note : {meilleure_etudiant[2]:.1f}/20 (par {meilleure_etudiant[0]})")
    print(f"Pire note : {pire_etudiant[2]:.1f}/20 (par {pire_etudiant[0]})")
    print("-" * 30)


def rechercher_etudiant(classe):
    if not classe:
        print("\nLa classe est vide.")
        return
        
    terme = input("Entrez le nom ou une partie du nom à rechercher : ").strip().lower()
    
    resultats = []
    
    for index, (nom, age, note) in enumerate(classe):
        if terme in nom.lower():
            resultats.append([
                str(index + 1), 
                nom, 
                age, 
                f"{note:.1f}/20"
            ])

    if resultats:
        print(f"\n Résultats de la recherche pour '{terme}'")
        afficher_classe(classe, resultats) 
    else:
        print(f"\nAucun étudiant trouvé pour '{terme}'.")


def afficher_menu():
    print("MENU PRINCIPAL")
    print("1 : Afficher tous les étudiants")
    print("2 : Ajouter un étudiant")
    print("3 : Supprimer un étudiant")
    print("4 : Modifier un étudiant")
    print("5 : Calculer/afficher statistiques")
    print("6 : Rechercher par nom") 
    print("S : Sauvegarder la classe (JSON)") 
    print("q : Quitter")

def main():
    classe = charger_classe() 
    
    while True:
        afficher_menu()
        choix = input("Veiller entrer votre choix: ").strip().lower()

        if choix == '1':
            afficher_classe(classe)
        elif choix == '2':
            ajouter_etudiant(classe)
        elif choix == '3':
            supprimer_etudiant(classe)
        elif choix == '4':
            modifier_etudiant(classe)
        elif choix == '5':
            afficher_statistiques(classe)
        elif choix == '6':
            rechercher_etudiant(classe)
        elif choix == 's':
            sauvegarder_classe(classe)
        elif choix == 'q':
            print("\nProgramme terminé. Au revoir !")
            break
        else:
            print("\nOption inconnue.")

if __name__ == "__main__":
    main()