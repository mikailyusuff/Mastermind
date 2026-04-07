import unittest
import pytest
from unittest.mock import patch, call
from Farbe import Farbe
from MenschRater import MenschRater
from RueckmeldungCode import RueckmeldungCode
from Farbcode import Farbcode

class TestMenschRater(unittest.TestCase):



    def test_code_herausfinden_happy_path_superhirn(self):
        
        #Farben: 1=ROT, 2=GRÜN, 3=GELB, 4=BLAU, 5=ORANGE, 6=BRAUN, 7=WEIß, 8=SCHWARZ
        with patch('builtins.input', side_effect=['2', '3', '1', '1']):
            rater = MenschRater(4, 6)

            rueckmeldung = RueckmeldungCode(1, 2)
            farbcode = rater.code_herausfinden(rueckmeldung)

            expected_farbcode = [Farbe.GRUEN, Farbe.GELB, Farbe.ROT, Farbe.ROT]

            assert farbcode.code == expected_farbcode
    
    def test_code_herausfinden_happy_path_verschiedene_rueckmeldung(self):
        
        #Farben: 1=ROT, 2=GRÜN, 3=GELB, 4=BLAU, 5=ORANGE, 6=BRAUN, 7=WEIß, 8=SCHWARZ
        with patch('builtins.input', side_effect=['2', '3', '1', '1']):
            rater = MenschRater(4, 6)

            rueckmeldung = RueckmeldungCode(4, 0)
            farbcode = rater.code_herausfinden(rueckmeldung)

            expected_farbcode = [Farbe.GRUEN, Farbe.GELB, Farbe.ROT, Farbe.ROT]

            assert farbcode.code == expected_farbcode
    
    

    def test_code_herausfinden_happy_path2_superhirn(self):
        
        #Farben: 1=ROT, 2=GRÜN, 3=GELB, 4=BLAU, 5=ORANGE, 6=BRAUN, 7=WEIß, 8=SCHWARZ
        with patch('builtins.input', side_effect=['1', '3', '6', '5']):
            rater = MenschRater(4, 6)

            rueckmeldung = RueckmeldungCode(1, 2)
            farbcode = rater.code_herausfinden(rueckmeldung)

            expected_farbcode = [Farbe.ROT, Farbe.GELB, Farbe.BRAUN, Farbe.ORANGE]

            assert farbcode.code == expected_farbcode

    def test_code_herausfinden_happy_path_superSuperhirn(self):
        
        #Farben: 1=ROT, 2=GRÜN, 3=GELB, 4=BLAU, 5=ORANGE, 6=BRAUN, 7=WEIß, 8=SCHWARZ
        with patch('builtins.input', side_effect=['1', '3', '6', '5', '4']):
            rater = MenschRater(5, 8)

            rueckmeldung = RueckmeldungCode(0, 2)
            farbcode = rater.code_herausfinden(rueckmeldung)

            expected_farbcode = [Farbe.ROT, Farbe.GELB, Farbe.BRAUN, Farbe.ORANGE, Farbe.BLAU]

            assert farbcode.code == expected_farbcode


    def test_code_herausfinden_falsche_Zahl(self):
        #Farben: 1=ROT, 2=GRÜN, 3=GELB, 4=BLAU, 5=ORANGE, 6=BRAUN, 7=WEIß, 8=SCHWARZ
        with patch('builtins.input', side_effect=['10', '3', '6', '5', '4']), \
            patch('builtins.print') as mock_print:

            rater = MenschRater(4, 6)
            rueckmeldung = RueckmeldungCode(1, 2)
            rater.code_herausfinden(rueckmeldung)

            mock_print.assert_any_call("Zahl muss zwischen 1 und 6 sein!")
            

    def test_code_herausfinden_keine_Zahl(self):
        #Farben: 1=ROT, 2=GRÜN, 3=GELB, 4=BLAU, 5=ORANGE, 6=BRAUN, 7=WEIß, 8=SCHWARZ
        with patch('builtins.input', side_effect=['1', '3', '6', 'a', '4']), \
            patch('builtins.print') as mock_print:

            rater = MenschRater(4, 6)
            rueckmeldung = RueckmeldungCode(1, 2)
            rater.code_herausfinden(rueckmeldung)

            mock_print.assert_any_call("Bitte Zahl eingeben!")


    def test_code_herausfinden_rueckmeldung_angezeigt(self):
        #Farben: 1=ROT, 2=GRÜN, 3=GELB, 4=BLAU, 5=ORANGE, 6=BRAUN, 7=WEIß, 8=SCHWARZ
        with patch('builtins.input', side_effect=['1', '3', '6', '5', '4']), \
            patch('builtins.print') as mock_print:

            rater = MenschRater(5, 8)
            rueckmeldung = RueckmeldungCode(1, 2)
            rater.code_herausfinden(rueckmeldung)

            mock_print.assert_any_call(f"Rueckmeldung ist {rueckmeldung}!")






if __name__ == '__main__':
    unittest.main()
