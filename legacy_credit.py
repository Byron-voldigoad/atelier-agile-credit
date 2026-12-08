SEUIL_ENDETTEMENT_DEFAUT = 0.35


def valider_donnees_demande(nom: str, montant: float, duree: int, revenu: float) -> list[str]:
    """Valide les paramètres d'entrée et retourne la liste des erreurs détectées."""
    erreurs: list[str] = []

    if not isinstance(nom, str) or not nom.strip():
        erreurs.append("Nom invalide")
    if isinstance(montant, bool) or not isinstance(montant, (int, float)) or montant <= 0:
        erreurs.append("Montant invalide")
    if isinstance(duree, bool) or not isinstance(duree, int) or duree <= 0:
        erreurs.append("Durée invalide")
    if isinstance(revenu, bool) or not isinstance(revenu, (int, float)) or revenu <= 0:
        erreurs.append("Revenu invalide")

    return erreurs


def calculer_echeance_mensuelle_simple(montant: float, duree: int) -> float:
    """Calcule la mensualité simple sur la durée donnée."""
    return montant / duree


def est_demande_acceptable(
    echeance: float,
    revenu: float,
    seuil_endettement: float = SEUIL_ENDETTEMENT_DEFAUT,
) -> bool:
    """Vérifie si l'échéance respecte le seuil maximal d'endettement."""
    if seuil_endettement < 0:
        raise ValueError("Le seuil d'endettement doit être positif ou nul.")
    return echeance <= revenu * seuil_endettement


def traiter_demande_credit(
    nom: str,
    montant: float,
    duree: int,
    revenu: float,
    seuil_endettement: float = SEUIL_ENDETTEMENT_DEFAUT,
) -> dict:
    """Orchestre validation, calcul et décision sans effet de bord d'affichage."""
    erreurs = valider_donnees_demande(nom, montant, duree, revenu)
    if erreurs:
        return {
            "valide": False,
            "acceptable": False,
            "echeance": None,
            "erreurs": erreurs,
        }

    echeance = round(calculer_echeance_mensuelle_simple(montant, duree), 2)
    acceptable = est_demande_acceptable(echeance, revenu, seuil_endettement)
    return {
        "valide": True,
        "acceptable": acceptable,
        "echeance": echeance,
        "erreurs": [],
    }


def formater_resultat_demande(resultat: dict) -> str:
    """Produit une chaîne exploitable pour l'affichage ou le reporting."""
    if not resultat.get("valide"):
        return "Demande rejetée : " + ", ".join(resultat.get("erreurs", []))
    if resultat.get("acceptable"):
        return "Demande acceptable"
    return "Demande non acceptable"