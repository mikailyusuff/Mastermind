import pytest
from Farbcode import Farbcode
from Farbe import Farbe


def test_initialization():
   # 4 Farben
    code4 = Farbcode(Farbe.ROT, Farbe.GELB, Farbe.BLAU, Farbe.GRUEN)
    assert len(code4.code) == 4
    assert code4.anzahl == 4
    assert code4.code == [Farbe.ROT, Farbe.GELB, Farbe.BLAU, Farbe.GRUEN]

    # 5 Farben - supersuperhirn
    code5 = Farbcode(Farbe.ROT, Farbe.GELB, Farbe.BLAU, Farbe.GRUEN, Farbe.ORANGE)
    assert len(code5.code) == 5
    assert code5.anzahl == 5


def test_get_item():
    code = Farbcode(Farbe.ROT, Farbe.GELB, Farbe.BLAU, Farbe.GRUEN)

    assert code.__getitem__(0) == Farbe.ROT
    assert code.__getitem__(1) == Farbe.GELB
    assert code.__getitem__(2) == Farbe.BLAU
    assert code.__getitem__(3) == Farbe.GRUEN

    assert code[0] == Farbe.ROT
    assert code[1] == Farbe.GELB
    assert code[2] == Farbe.BLAU
    assert code[3] == Farbe.GRUEN

    code5 = Farbcode(Farbe.ROT, Farbe.GELB, Farbe.BLAU, Farbe.GRUEN, Farbe.ORANGE)
    assert code5[4] == Farbe.ORANGE


def test_set_item():
    code = Farbcode(Farbe.ROT, Farbe.GELB, Farbe.BLAU, Farbe.GRUEN)

    code[1] = Farbe.BLAU
    assert code[1] == Farbe.BLAU
    assert code.code[1] == Farbe.BLAU

    code[0] = Farbe.SCHWARZ
    code[2] = Farbe.WEISS
    code[3] = Farbe.ORANGE

    assert code[0] == Farbe.SCHWARZ
    assert code[2] == Farbe.WEISS
    assert code[3] == Farbe.ORANGE


def test_get_index():
    code = Farbcode(Farbe.ROT, Farbe.GELB, Farbe.BLAU, Farbe.GRUEN)

    assert code.get_index(Farbe.ROT) == 0
    assert code.get_index(Farbe.GELB) == 1
    assert code.get_index(Farbe.BLAU) == 2
    assert code.get_index(Farbe.GRUEN) == 3

    code_dup = Farbcode(Farbe.ROT, Farbe.ROT, Farbe.BLAU, Farbe.BLAU)
    assert code_dup.get_index(Farbe.ROT) == 0
    assert code_dup.get_index(Farbe.BLAU) == 2


def test_get_index_not_found():
    code = Farbcode(Farbe.ROT, Farbe.ROT, Farbe.BLAU, Farbe.BLAU)

    with pytest.raises(ValueError):
        code.get_index(Farbe.GRUEN)

    with pytest.raises(ValueError):
        code.get_index(Farbe.ORANGE)


def test_str_representation():
    code = Farbcode(Farbe.ROT, Farbe.GELB, Farbe.BLAU, Farbe.GRUEN)

    expected = f"[{Farbe.ROT.name}, {Farbe.GELB.name}, {Farbe.BLAU.name}, {Farbe.GRUEN.name}]"
    assert str(code) == expected

    # mit None
    code_with_none = Farbcode(Farbe.ROT, None, Farbe.BLAU, None)
    expected_none = "[ROT, GRAU, BLAU, GRAU]"
    assert str(code_with_none) == expected_none

    # 5 Farben
    code5 = Farbcode(Farbe.ROT, Farbe.GELB, Farbe.BLAU, Farbe.GRUEN, Farbe.ORANGE)
    expected5 = f"[{Farbe.ROT.name}, {Farbe.GELB.name}, {Farbe.BLAU.name}, {Farbe.GRUEN.name}, {Farbe.ORANGE.name}]"
    assert str(code5) == expected5


def test_len():
    code4 = Farbcode(Farbe.ROT, Farbe.GELB, Farbe.BLAU, Farbe.GRUEN)
    assert len(code4.code) == 4
    assert code4.anzahl == 4

    code5 = Farbcode(Farbe.ROT, Farbe.GELB, Farbe.BLAU, Farbe.GRUEN, Farbe.ORANGE)
    assert len(code5.code) == 5
    assert code5.anzahl == 5


def test_contains():
    code = Farbcode(Farbe.ROT, Farbe.GELB, Farbe.BLAU, Farbe.GRUEN)

    assert Farbe.ROT in code.code
    assert Farbe.GELB in code.code
    assert Farbe.BLAU in code.code
    assert Farbe.GRUEN in code.code
    assert Farbe.ORANGE not in code.code


def test_edge_cases():

    # 8 Farben - max für supersuperhirn
    code_max = Farbcode(
        Farbe.ROT, Farbe.GRUEN, Farbe.GELB, Farbe.BLAU,
        Farbe.ORANGE, Farbe.BRAUN, Farbe.WEISS, Farbe.SCHWARZ
    )
    assert len(code_max.code) == 8
    assert code_max.anzahl == 8


def test_iteration():
    code = Farbcode(Farbe.ROT, Farbe.GELB, Farbe.BLAU, Farbe.GRUEN)

    colors = []
    for farbe in code.code:
        colors.append(farbe)

    assert colors == [Farbe.ROT, Farbe.GELB, Farbe.BLAU, Farbe.GRUEN]
