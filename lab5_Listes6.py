import copy
classe = [
    ["Alice", 20, 15.5],
    ["Bob", 22, 12.0],
    ["Charlie", 21, 18.0],
    ["David", 20, 15.5]
]
for etudiant in classe:
    print(etudiant)
print("-" * 30)
classe.sort(key=lambda ligne: ligne[2], reverse=True)
print("Liste triée:")
for etudiant in classe:
    print(etudiant)

total_notes = 0
for etudiant in classe:
    total_notes += etudiant[2]

moyenne = total_notes / len(classe)
print(f"\nMoyenne des notes: {moyenne:.2f}")
print("-" * 30)
print("Recherche")

def rechercher_etudiant(nom_recherche, liste_classe):
    for etudiant in liste_classe:
        if etudiant[0].lower() == nom_recherche.lower():
            return etudiant
    return None

def verifier_presence(nom_recherche, liste_classe):
    noms_seuls = [etudiant[0] for etudiant in liste_classe]
    return nom_recherche in noms_seuls

nom_a_chercher = input("Entrez un nom d'étudiant à rechercher: ")
resultat_recherche = rechercher_etudiant(nom_a_chercher, classe)

if resultat_recherche:
    print(f"Trouvé: {resultat_recherche}")
else:
    print(f"L'étudiant '{nom_a_chercher}' n'a pas été trouvé.")
print(f"Présence simple de '{nom_a_chercher}': {verifier_presence(nom_a_chercher, classe)}")
print("-" * 30)
print("Copie superficielle vs profonde")
classe[0][2] = [classe[0][2], 19.0]
classe[1][2] = [classe[1][2], 14.0] 
print(f"Classe avant copie: {classe[0][2]}")
classe_copie = classe[:]
classe_copie[0][2][0] = 9.0 

print(f"\nAprès Copie Superficielle & Modification:")
print(f"Classe Originale : {classe[0][2]} <- (Original CHANGE aussi)")
print(f"Classe Copie : {classe_copie[0][2]}")
classe[0][2] = [15.5, 19.0]
classe_profonde = copy.deepcopy(classe)
classe_profonde[0][2][0] = 7.0 

print(f"\nAprès Copie Profonde & Modification:")
print(f"Classe Originale : {classe[0][2]}")
print(f"Classe Copie Profonde : {classe_profonde[0][2]} <- (Structures séparées)")
print("-" * 30)

print("Conversion en dictionnaires")
liste_dictionnaires = []
champs = ["nom", "age", "note"]
for etudiant in classe:
    dico_etudiant = dict(zip(champs, etudiant))
    liste_dictionnaires.append(dico_etudiant)

print("Liste transformée en liste de dictionnaires:")
for dico in liste_dictionnaires:
    print(dico)

print(f"\nAccès par clé (note de Bob): {liste_dictionnaires[1]['note']}")
print(f"Accès par clé (étudiant de Charlie): {liste_dictionnaires[2]['nom']}")