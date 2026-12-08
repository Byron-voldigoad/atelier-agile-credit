def verifier_recevabilite(
    client_id: str,
    montant: float,
    duree_mois: int,
    revenu_mensuel: float,
    echeance_mensuelle: float,
    seuil_endettement: float = 0.35,
) -> dict:
    """Vérifie les critères élémentaires de recevabilité d'une demande de crédit."""
    if not isinstance(client_id, str) or not client_id.strip():
        return {"recevable": False, "motif": "Identifiant client vide ou invalide"}

    if isinstance(montant, bool) or not isinstance(montant, (int, float)) or montant <= 0:
        return {"recevable": False, "motif": "Montant demandé invalide"}

    if isinstance(duree_mois, bool) or not isinstance(duree_mois, int) or not (1 <= duree_mois <= 60):
        return {"recevable": False, "motif": "Durée hors plage (1 à 60 mois)"}

    if isinstance(revenu_mensuel, bool) or not isinstance(revenu_mensuel, (int, float)) or revenu_mensuel <= 0:
        return {"recevable": False, "motif": "Revenu mensuel invalide"}

    if isinstance(echeance_mensuelle, bool) or not isinstance(echeance_mensuelle, (int, float)) or echeance_mensuelle < 0:
        return {"recevable": False, "motif": "Échéance mensuelle invalide"}

    if echeance_mensuelle > revenu_mensuel * seuil_endettement:
        return {"recevable": False, "motif": "Échéance supérieure au seuil d'endettement"}

    return {"recevable": True, "motif": "Demande recevable"}