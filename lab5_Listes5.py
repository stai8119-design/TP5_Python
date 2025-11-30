classe = [
    ["Alice", 20, 15.5],
    ["Eve", 19, 14.0],
    ["Charlie", 21, 16.5]
]

for etudiant in classe:
    nom = etudiant[0]
    age = etudiant[1]
    note = etudiant[2]
    print(f"{nom} a {age} ans et une note de {note}")
    