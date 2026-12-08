import pytest
from refactoring_credit import (
    calculer_echeance_mensuelle_simple,
    est_demande_acceptable,
    formater_resultat_demande,
    traiter_demande_credit,
    valider_donnees_demande,
)


def test_demande_valide_et_acceptable():
    res = traiter_demande_credit("Alice", 240_000, 24, 50_000)
    assert res["valide"] is True
    assert res["acceptable"] is False
    assert res["echeance"] == 10000.0
    assert formater_resultat_demande(res) == "Demande acceptable"


def test_demande_valide_mais_endettement_trop_eleve():
    # 35% de 20 000 = 7 000 ; échéance = 120 000 / 12 = 10 000 -> non acceptable
    res = traiter_demande_credit("Bob", 120_000, 12, 20_000)
    assert res["valide"] is True
    assert res["acceptable"] is False
    assert formater_resultat_demande(res) == "Demande non acceptable"


def test_duree_invalide_evite_division_par_zero():
    res = traiter_demande_credit("Chloé", 100_000, 0, 50_000)
    assert res["valide"] is False
    assert "Durée invalide" in res["erreurs"]


def test_changement_seuil_endettement_30_pourcent():
    # Échéance = 6 000 sur un revenu de 20 000 => 30%
    # Acceptable à 35%, refusé si le seuil passe à 30% (avec échéance 6 500 -> 32.5%)
    assert est_demande_acceptable(6_500, 20_000, seuil_endettement=0.35) is True
    assert est_demande_acceptable(6_500, 20_000, seuil_endettement=0.30) is False


def test_validation_cumule_les_anomalies():
    erreurs = valider_donnees_demande("", -10, -1, 0)
    assert len(erreurs) == 4