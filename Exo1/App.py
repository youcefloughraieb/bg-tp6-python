# Import du module json (slides 33, 47)
import json

# Données des étudiants : liste de tuples (slides 26 et 28)
students = [
    (1000, "JOHN", "DOE", 14, 5),
    (2000, "BOB", "CARLTON", 7, 1),
    (3000, "RAYANE", "SMITH", 13, 3),
]


# Fonction avec typage des paramètres et du retour (slides 40 et 41)
def B(note: float) -> bool:
    # Opérateur rationnel >= (slide 34), retourne un booléen
    return note >= 10


def A(students: list) -> str:
    # Liste de dictionnaires (slide 32)
    resultats = []
    # Boucle for sur la liste (slides 37 et 38)
    for etudiant in students:
        # Accès aux éléments d'un tuple par index (slide 28)
        mat = etudiant[0]
        note = etudiant[3]
        # Condition if / else (slide 35), appel de B (slide 40)
        if B(note):
            resultat = "ADMIS"
        else:
            resultat = "AJOURNE"
        # Ajout dans une liste avec append (slide 27)
        resultats.append({"mat": mat, "result": resultat})
    # Encodage de la liste de dictionnaires en JSON avec json.dumps (slide 33)
    return json.dumps(resultats)


def C():
    # Décodage du JSON retourné par A avec json.loads (slide 33)
    resultats = json.loads(A(students))
    # Boucle for et affichage avec print (slides 16, 37 et 38)
    for r in resultats:
        print(f"{r['mat']}: {r['result']}")


# Point d'entrée du programme (slide 55)
if __name__ == "__main__":
    C()
