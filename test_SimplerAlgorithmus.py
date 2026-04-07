import unittest
import pytest
from unittest.mock import patch, call
from Algorithmus import KnuthAlgorithmus, SimplerAlgorithmus
from Farbcode import Farbcode
from Farbe import Farbe
from RueckmeldungCode import RueckmeldungCode
from ComputerCodierer import ComputerCodierer
from ComputerRater import ComputerRater
from Anleitung import Anleitung
from Sprache import Deutsch
from Spiel import SuperHirn, SuperSuperHirn


class TestKnuthAlgorithmus(unittest.TestCase):
    
    def test_cartesian_product(self):

        algo = KnuthAlgorithmus()
        result = list(algo.cartesian_product(*[1, 2, 3], positions=2))
        expected_result = [(1, 1), (1, 2), (1, 3), (2, 2), (3, 3), (2, 3), (2, 1), (3, 1), (3, 2)]
        assert sorted(result) == sorted(expected_result)


    def test_erstelle_score_dict(self):
        algo = KnuthAlgorithmus()
        result = algo.erstelle_score_dictionary()
        expected = {}

        assert expected == result

    
    def test_erstelle_feedback(self):
        algo = KnuthAlgorithmus()
        ratecode = (1, 2, 3, 4)
        geheimcode = (2, 3, 6, 4)
        score_dictionary = {}
        score_dictionary[ratecode] = {}
        #expected
        expected_schwarz, expected_weiss = 1, 2

        #actual result
        result_schwarz, result_weiss = algo.erstelle_feedback(ratecode, geheimcode)

        assert expected_schwarz == result_schwarz
        assert expected_weiss == result_weiss

        

    def test_berechne_rueckmeldung(self):
        algo = KnuthAlgorithmus()
        result_schwarz, result_weiss = algo.berechne_rueckmeldung((1, 4, 2, 5), (1, 2, 3, 4))
        expected_schwarz = 1
        expected_weiss = 2

        assert result_schwarz == expected_schwarz
        assert result_weiss == expected_weiss
    
    def test_berechne_rueckmeldung_alle_farben_gleich(self):
        algo = KnuthAlgorithmus()
        result_schwarz, result_weiss = algo.berechne_rueckmeldung((2, 4, 2, 5), (2, 4, 2, 5))
        expected_schwarz = 4
        expected_weiss = 0

        assert result_schwarz == expected_schwarz
        assert result_weiss == expected_weiss

    
    def test_berechne_rueckmeldung_keine_farben_gleich(self):
        algo = KnuthAlgorithmus()
        result_schwarz, result_weiss = algo.berechne_rueckmeldung((2, 4, 2, 5), (1, 1, 1, 1))
        expected_schwarz = 0
        expected_weiss = 0

        assert result_schwarz == expected_schwarz
        assert result_weiss == expected_weiss

    def test_berechne_rueckmeldung_supersuperhirn(self):
        algo = KnuthAlgorithmus()
        result_schwarz, result_weiss = algo.berechne_rueckmeldung((2, 4, 2, 5, 7), (2, 4, 1, 3, 5))
        expected_schwarz = 2
        expected_weiss = 1

        assert result_schwarz == expected_schwarz
        assert result_weiss == expected_weiss

    def test_raten_erster_rateversuch_superhirn(self):
        algo = KnuthAlgorithmus()
        actual_result = algo.raten(None, 4, 6)   

        expected = [Farbe(1), Farbe(1), Farbe(2), Farbe(2)]
        
        for i in range(0, 4):
            assert expected[i] == actual_result[i]

    def test_raten_erster_rateversuch_supersuperhirn(self):
        algo = KnuthAlgorithmus()
        actual_result = algo.raten(None, 5, 8)   

        expected = [Farbe(1), Farbe(1), Farbe(2), Farbe(2), Farbe(3)]
        
        for i in range(0, 5):
            assert expected[i] == actual_result[i]


    def test_raten_nur_ein_moeglicher_geheimcode(self):
        algo = KnuthAlgorithmus()
        algo.answer_list = [(1, 1, 2, 2,), (1, 2, 4, 6)]
        algo.alter_rateversuch = (1, 1, 2, 2)
        algo.moegliche_geheimcodes = [(1, 2, 4, 6)] #nur noch ein code in moegliche_geheimcodes
        algo.schon_geratene_codes = []
        rueckmeldung = RueckmeldungCode(1, 1, 4) #ein schwarzer und ein weisser stecker
        
        actual = algo.raten(rueckmeldung, 4, 6)
        expected = [Farbe(1), Farbe(2), Farbe(4), Farbe(6)]
        
        for i in range(0, 4):
            assert actual[i] == expected[i]
        
    def test_raten_geheimcode_innerhalb_5_zuege_superhirn(self): 
        #testet ob der Algorithmus immer innerhalb von 5 Zügen den Geheimcode findet
        
        #50 Spiele werden getestet
        for i in range(1, 50):
            algo = KnuthAlgorithmus()

            codierer = ComputerCodierer(steck_plaetze=4, farbe_anzahl=6)
            rater = ComputerRater(algo, steck_plaetze=4, farbe_anzahl=6)
            anleitung = Anleitung("")
            sprache = Deutsch()
            spiel = SuperHirn(4, 6, codierer, rater, anleitung, sprache)
            spiel.spielen()
            assert(len(spiel._zug_list) <= 5)

    def test_raten_geheimcode_innerhalb_5_zuege_supersuperhirn(self): 
        #testet ob der Algorithmus immer innerhalb von 7 Zügen den Geheimcode findet
        
        #50 Spiele werden getestet
        for i in range(1, 50):
            algo = KnuthAlgorithmus()

            codierer = ComputerCodierer(steck_plaetze=5, farbe_anzahl=8)
            rater = ComputerRater(algo, steck_plaetze=5, farbe_anzahl=8)
            anleitung = Anleitung("")
            sprache = Deutsch()
            spiel = SuperSuperHirn(5, 8, codierer, rater, anleitung, sprache)
            spiel.spielen()
            assert(len(spiel._zug_list) <= 7)


    


if __name__ == '__main__':
    unittest.main()