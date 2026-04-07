import unittest
from unittest.mock import Mock, patch
import pytest
from ComputerRater import ComputerRater

from RueckmeldungCode import RueckmeldungCode
from Farbe import Farbe
from Farbcode import Farbcode

class TestComputerRater(unittest.TestCase):

    def test_code_herausfinden_happy_path_superhirn(self):
        
        #Farben: 1=ROT, 2=GRÜN, 3=GELB, 4=BLAU, 5=ORANGE, 6=BRAUN, 7=WEIß, 8=SCHWARZ
        expected_from_raten = [Farbe.GRUEN, Farbe.GELB, Farbe.ROT, Farbe.ROT]
        rueckmeldung = RueckmeldungCode(1, 2)
        
        mock_algorithmus = Mock()
        mock_algorithmus.raten.return_value = expected_from_raten
        rater = ComputerRater(mock_algorithmus, 4, 6)

        expected_farbcode = [Farbe.GRUEN, Farbe.GELB, Farbe.ROT, Farbe.ROT]
        
        farbcode = rater.code_herausfinden(rueckmeldung)
        assert expected_farbcode == expected_from_raten


    def test_code_herausfinden_happy_path_superSuperhirn(self):
        
        #Farben: 1=ROT, 2=GRÜN, 3=GELB, 4=BLAU, 5=ORANGE, 6=BRAUN, 7=WEIß, 8=SCHWARZ
        expected_from_raten = [Farbe.GRUEN, Farbe.BLAU, Farbe.ROT, Farbe.ROT, Farbe.SCHWARZ]
        rueckmeldung = RueckmeldungCode(1, 2)
        
        mock_algorithmus = Mock()
        mock_algorithmus.raten.return_value = expected_from_raten
        rater = ComputerRater(mock_algorithmus, 5, 8)

        expected_farbcode = [Farbe.GRUEN, Farbe.BLAU, Farbe.ROT, Farbe.ROT, Farbe.SCHWARZ]
        farbcode = rater.code_herausfinden(rueckmeldung)

        assert expected_farbcode == expected_from_raten


    def test_code_herausfinden_rueckmeldung_angezeigt(self):
        #Farben: 1=ROT, 2=GRÜN, 3=GELB, 4=BLAU, 5=ORANGE, 6=BRAUN, 7=WEIß, 8=SCHWARZ
        with patch('builtins.print') as mock_print:
            rueckmeldung = RueckmeldungCode(2, 2)
            mock_algorithmus = Mock()
            rater = ComputerRater(mock_algorithmus, 5, 8)
            rater.code_herausfinden(rueckmeldung)

            mock_print.assert_any_call(f"Rueckmeldung ist {rueckmeldung}!")

    
if __name__ == '__main__':
    unittest.main()