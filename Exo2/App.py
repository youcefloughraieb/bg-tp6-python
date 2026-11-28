# Import du module json (slides 33 et 47)
import json

# Liste C de comptes, chaque compte est un dictionnaire (slides 31 et 32)
C = [
    {"nom": "compte1", "solde": 1500},
    {"nom": "compte2", "solde": 800},
    {"nom": "compte3", "solde": 2500},
    {"nom": "compte4", "solde": 1000},
]


def deposer(c: dict, somme: float) -> str:
    # Validation du montant avec condition if et operateur rationnel (slides 34 et 35)
    if somme <= 0:
        return json.dumps({"erreur": "montant invalide"})
    # Modification d'un dictionnaire (slide 31), passage par reference (slide 40)
    c["solde"] = c["solde"] + somme
    # Encodage en JSON avec json.dumps (slide 33)
    return json.dumps({"compte": c["nom"], "solde": c["solde"]})


def retirer(c: dict, somme: float) -> str:
    # Validation du montant avec operateur logique 'or (slides 34 et 35)
    if somme <= 0 or somme > c["solde"]:
        return json.dumps({"erreur": "montant invalide"})
    c["solde"] = c["solde"] - somme
    return json.dumps({"compte": c["nom"], "solde": c["solde"]})


def afficher(c: list) -> str:
    total = 0
    # Boucle for (slide 38) et incrementation += (slide 34)
    for compte in c:
        total += compte["solde"]
    # Affichage du solde total avec print (slide 16)
    print(f"Solde total : {total}")
    return json.dumps({"total": total})


def filtre1000(c: list) -> str:
    # List comprehension avec condition (slide 39)
    resultat = [
        {"compte": x["nom"], "solde": x["solde"]}
        for x in c
        if x["solde"] >= 1000
    ]
    return json.dumps(resultat)


def trier_comptes(c: list) -> str:
    # sorted avec lambda (slide 42), puis reverse() pour l'ordre decroissant (slide 27)
    resultat = sorted(c, key=lambda x: x["solde"])
    resultat.reverse()
    return json.dumps(resultat)


# Point d'entree du programme (slide 55)
if __name__ == "__main__":
    print(deposer(C[0], 500))
    print(retirer(C[1], 200))
    print(afficher(C))
    print(filtre1000(C))
    print(trier_comptes(C))