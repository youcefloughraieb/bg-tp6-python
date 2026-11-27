# Donnees initiales
students = [
    (1000, "JOHN", "DOE", 14, 5),
    (2000, "BOB", "CARLTON", 7, 1),
    (3000, "RAYNE", "SMITH", 13, 3)
]
# Fonction B : Prend un float, retourne un booleen (Logique conditionnelle)
def B(note: float) -> bool:n
# Un etudiant est admis si sa note >= 10
    if note >= 10:
        return True
    else:
        return False
# Fonction A : Prend une liste, retourne un objet JSON (liste de dictionnaires)
def A(students: list) -> list:
    resultats_json = []
    for etudiant in students:
        mat = etudiant[0] # Extraction du matricule
        note = etudiant[3] # Extraction de la note

        est_admis = B(note)
        resultat = "ADMIS" if est_admis else "AJOURNE"

# Création de l'objet JSON pour cet etudiant
        resultats_json.append({"mat": mat, "result": resultat})
    return resultats_json

# Fonction C : Appelle B et affiche les resultats
def C(students: list):
    for etudiant in students:
        mat = etudiant[0]
        note = etudiant[3]
# Appel de B pour verifier la condition
        if B(note):
            print(f"{mat}: ADMIS")
        else:
            print(f"{mat}: AJOURNE")

# Bloc d'exécution principal
if __name__ == "__main__":
    print("Resultat de la fonction A (JSON)")
    print(A(students))
    print("\n Résultat de la fonction C (Affichage)")
    C(students)
