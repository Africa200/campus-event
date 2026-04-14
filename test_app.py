import pytest
from app import calculer_prix_panier, verifier_age


def test_panier_normal():
    assert calculer_prix_panier([10, 5, 3]) == 18


def test_panier_vide():
    assert calculer_prix_panier([]) == 0


def test_majeur():
    assert verifier_age(20) is True


def test_mineur():
    assert verifier_age(16) is False


def test_panier_type_invalide():
    with pytest.raises(TypeError):
        calculer_prix_panier("pas une liste")


def test_age_type_invalide():
    with pytest.raises(TypeError):
        verifier_age("pas un entier")