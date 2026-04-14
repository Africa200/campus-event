def calculer_prix_panier(articles):
    """Calcule le prix total d'un panier."""
    if not isinstance(articles, list):
        raise TypeError("articles doit être une liste")
    return sum(articles)


def verifier_age(age):
    """Vérifie si un utilisateur est majeur."""
    if not isinstance(age, int):
        raise TypeError("age doit être un entier Abdoulfatah")
    return age >= 18