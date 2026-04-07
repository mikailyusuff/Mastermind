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

class TestSimplerAlgorithmus(unittest.TestCase):

    def test_cartesian_product(self):

        algo = SimplerAlgorithmus()
        result = list(algo.cartesian_product(*[1, 2, 3], positions=2))
        expected_result = [(1, 1), (1, 2), (1, 3), (2, 2), (3, 3), (2, 3), (2, 1), (3, 1), (3, 2)]
        assert sorted(result) == sorted(expected_result)

    def test_erstelle_score_dict(self):
        algo = SimplerAlgorithmus()
        result = algo.erstelle_score_dictionary()
        expected = {}

        assert expected == result

    def test_erstelle_feedback(self):
        algo = SimplerAlgorithmus()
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
        algo = SimplerAlgorithmus()
        result_schwarz, result_weiss = algo.berechne_rueckmeldung((1, 4, 2, 5), (1, 2, 3, 4))
        expected_schwarz = 1
        expected_weiss = 2

        assert result_schwarz == expected_schwarz
        assert result_weiss == expected_weiss

    def test_berechne_rueckmeldung_alle_farben_gleich(self):
        algo = SimplerAlgorithmus()
        result_schwarz, result_weiss = algo.berechne_rueckmeldung((2, 4, 2, 5), (2, 4, 2, 5))
        expected_schwarz = 4
        expected_weiss = 0

        assert result_schwarz == expected_schwarz
        assert result_weiss == expected_weiss

    
    def test_berechne_rueckmeldung_keine_farben_gleich(self):
        algo = SimplerAlgorithmus()
        result_schwarz, result_weiss = algo.berechne_rueckmeldung((2, 4, 2, 5), (1, 1, 1, 1))
        expected_schwarz = 0
        expected_weiss = 0

        assert result_schwarz == expected_schwarz
        assert result_weiss == expected_weiss

    def test_berechne_rueckmeldung_supersuperhirn(self):
        algo = SimplerAlgorithmus()
        result_schwarz, result_weiss = algo.berechne_rueckmeldung((2, 4, 2, 5, 7), (2, 4, 1, 3, 5))
        expected_schwarz = 2
        expected_weiss = 1

        assert result_schwarz == expected_schwarz
        assert result_weiss == expected_weiss

    def test_raten_geheimcode_prozente_superhirn(self): 
        #testet ob der Algorithmus immer innerhalb von 5 Zügen den Geheimcode findet
        verlorene_spiele = 0
        gewonnene_spiele = 0
        anz_spiele = 1000
        #50 Spiele werden getestet
        for i in range(0, anz_spiele):
            
            algo = SimplerAlgorithmus()

            codierer = ComputerCodierer(steck_plaetze=4, farbe_anzahl=6)
            rater = ComputerRater(algo, steck_plaetze=4, farbe_anzahl=6)
            anleitung = Anleitung("")
            sprache = Deutsch()
            spiel = SuperHirn(4, 6, codierer, rater, anleitung, sprache)
            spiel.spielen()
            if spiel.rater_gewonnen == True:
                gewonnene_spiele += 1
            else:
                verlorene_spiele += 1
        assert(gewonnene_spiele <= 700 and verlorene_spiele <= 500) 
        #der Rater soll nicht mehr als 70% der Spiele gewinnen und nicht mehr als 50% der Spiele verlieren

    def test_raten_geheimcode_prozente_supersuperhirn(self): 
        #testet ob der Algorithmus immer innerhalb von 5 Zügen den Geheimcode findet
        verlorene_spiele = 0
        gewonnene_spiele = 0
        anz_spiele = 1000
        #50 Spiele werden getestet
        for i in range(0, anz_spiele):
            
            algo = SimplerAlgorithmus()

            codierer = ComputerCodierer(steck_plaetze=5, farbe_anzahl=8)
            rater = ComputerRater(algo, steck_plaetze=5, farbe_anzahl=8)
            anleitung = Anleitung("")
            sprache = Deutsch()
            spiel = SuperSuperHirn(5, 8, codierer, rater, anleitung, sprache)
            spiel.spielen()
            if spiel.rater_gewonnen == True:
                gewonnene_spiele += 1
            else:
                verlorene_spiele += 1
        gewonnen_rate = gewonnene_spiele/anz_spiele
        verloren_rate = verlorene_spiele/anz_spiele
        assert(gewonnen_rate <= 0.7 and verloren_rate <= 0.6) 
        #der Rater soll nicht mehr als 70% der Spiele gewinnen und nicht mehr als 60% der Spiele verlieren

    
    

if __name__ == '__main__':
    unittest.main()