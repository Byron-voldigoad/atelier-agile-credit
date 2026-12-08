import pytest
from recevabilite import verifier_recevabilite


def test_demande_recevable():
    res = verifier_recevabilite("CLI-01", 500_000, 24, 300_000, 50_000)
    assert res["recevable"] is True


@pytest.mark.parametrize("client_id", ["", "   ", None])
def test_identifiant_invalide(client_id):
    res = verifier_recevabilite(client_id, 500_000, 24, 300_000, 50_000)
    assert res["recevable"] is False


@pytest.mark.parametrize("montant", [0, -1000])
def test_montant_invalide(montant):
    res = verifier_recevabilite("CLI-01", montant, 24, 300_000, 50_000)
    assert res["recevable"] is False


@pytest.mark.parametrize("duree", [0, 61, -5, 12.5, True])
def test_duree_hors_bornes_ou_type(duree):
    res = verifier_recevabilite("CLI-01", 500_000, duree, 300_000, 50_000)
    assert res["recevable"] is False


def test_revenu_invalide():
    res = verifier_recevabilite("CLI-01", 500_000, 24, 0, 50_000)
    assert res["recevable"] is False


def test_endettement_depasse_seuil():
    # 35% de 200 000 = 70 000 ; une échéance de 75 000 doit être refusée
    res = verifier_recevabilite("CLI-01", 500_000, 24, 200_000, 75_000)
    assert res["recevable"] is False


def test_endettement_exactement_au_seuil():
    # 35% de 200 000 = 70 000 ; pile à la limite, doit être accepté
    res = verifier_recevabilite("CLI-01", 500_000, 24, 200_000, 70_000)
    assert res["recevable"] is True