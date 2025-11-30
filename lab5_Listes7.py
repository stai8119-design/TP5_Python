
liste_a = [10, 20, 30]
liste_b = [40, 50, 60]

print(f"Liste A initiale: {liste_a}")
print(f"Liste B: {liste_b}")
liste_a.extend(liste_b)

print(f"Liste A après extend(B): {liste_a}")
print(f"liste_a est toujours une liste simple (pas de liste imbriquée) : {type(liste_a[0]) is int and type(liste_a) is list}")

notes = [12, 18, 5, 15, 9, 20, 14]
print(f"Liste des notes initiales: {notes}")

notes_transformees = [
    f"{note} (Excellent)" if note > 15 else str(note) 
    for note in notes
]
print(f"Transformation (si note > 15): {notes_transformees}")

notes_filtrees = [
    note 
    for note in notes 
    if note >= 10
]
print(f"Filtrage (note >= 10): {notes_filtrees}")
notes_combinees = [
    note * 2 
    for note in notes 
    if note % 2 == 0
]
print(f"Filtrage + Transformation: {notes_combinees}")