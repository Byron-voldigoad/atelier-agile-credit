import pytest
from credit import calculer_echeance


def test_t01_echeance_taux_positif():
    resultat = calculer_echeance(1_000_000, 0.01, 12)
    assert resultat == pytest.approx(88848.79, abs=0.05)


def test_t02_echeance_taux_nul():
    assert calculer_echeance(120_000, 0.0, 12) == 10000.0


@pytest.mark.parametrize("capital", [0, -50000])
def test_t03_t04_capital_invalide(capital):
    with pytest.raises(ValueError):
        calculer_echeance(capital, 0.01, 12)


def test_t05_taux_negatif():
    with pytest.raises(ValueError):
        calculer_echeance(100_000, -0.01, 12)


@pytest.mark.parametrize("duree", [0, -12])
def test_t06_t07_duree_non_positive(duree):
    with pytest.raises(ValueError):
        calculer_echeance(100_000, 0.01, duree)


@pytest.mark.parametrize("duree", [12.5, "12", True])
def test_t08_duree_non_entiere(duree):
    with pytest.raises((TypeError, ValueError)):
        calculer_echeance(100_000, 0.01, duree)