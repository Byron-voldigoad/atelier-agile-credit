def _valider_parametres(capital: float, taux_mensuel: float, nb_echeances: int) -> None:
    if isinstance(nb_echeances, bool) or not isinstance(nb_echeances, int):
        raise TypeError("La durée doit être un entier.")
    if capital <= 0:
        raise ValueError("Le capital doit être strictement positif.")
    if taux_mensuel < 0:
        raise ValueError("Le taux mensuel doit être positif ou nul.")
    if nb_echeances <= 0:
        raise ValueError("La durée doit être strictement positive.")


def calculer_echeance(capital: float, taux_mensuel: float, nb_echeances: int) -> float:
    _valider_parametres(capital, taux_mensuel, nb_echeances)

    if taux_mensuel == 0:
        mensualite = capital / nb_echeances
    else:
        facteur = (1 + taux_mensuel) ** (-nb_echeances)
        mensualite = (capital * taux_mensuel) / (1 - facteur)

    return round(mensualite, 2)