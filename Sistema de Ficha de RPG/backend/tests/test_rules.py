import pytest
from app.rules.attributes import modifier, proficiency_bonus, apply_racial_bonuses
from app.rules.combat import armor_class, max_hp, passive_perception
from app.rules.validation import validate_attributes

def test_modifier():
    assert modifier(8) == -1
    assert modifier(10) == 0
    assert modifier(15) == 2

def test_proficiency_bonus():
    assert proficiency_bonus(1) == 2
    assert proficiency_bonus(5) == 3
    assert proficiency_bonus(20) == 6

def test_racial_bonuses():
    base={"forca":10,"destreza":10,"constituicao":10,"inteligencia":10,"sabedoria":10,"carisma":10}
    assert apply_racial_bonuses(base,{"Destreza":2})["destreza"] == 12

def test_armor_class():
    assert armor_class(14) == 12
    assert armor_class(16,{"tipo_armadura":"media","classe_armadura":12}) == 14
    assert armor_class(16,{"tipo_armadura":"pesada","classe_armadura":16}) == 16
    assert armor_class(10,{"tipo_armadura":"leve","classe_armadura":11},True) == 13

def test_max_hp():
    assert max_hp(6,14,1) == 8
    assert max_hp(6,14,2) == 14

def test_passive_perception():
    assert passive_perception(14) == 12
    assert passive_perception(14,True,5) == 15

def test_attribute_validation():
    values={key:value for key,value in zip(("forca","destreza","constituicao","inteligencia","sabedoria","carisma"),[10]*6)}
    validate_attributes(values)
    with pytest.raises(ValueError):
        validate_attributes({"forca":10})
