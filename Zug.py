import pytest
from unittest.mock import patch, MagicMock
from MenschCodierer import MenschCodierer
from Farbcode import Farbcode
from Farbe import Farbe
from RueckmeldungCode import RueckmeldungCode


class TestMenschCodierer:

    def setup_method(self):
        """vor jedem Test aufgerufen"""
        self.codierer = MenschCodierer(steck_plaetze=4, farbe_anzahl=6)

    def test_initialisierung(self):
        assert self.codierer.steck_plaetze == 4
        assert self.codierer.farbe_anzahl == 6
        assert self.codierer.geheim_code is None

        codierer2 = MenschCodierer(steck_plaetze=5, farbe_anzahl=8)
        assert codierer2.steck_plaetze == 5
        assert codierer2.farbe_anzahl == 8

    @patch('builtins.input')
    @patch('builtins.print')
    def test_lege_geheim_code_fest(self, mock_print, mock_input):
        """geheimcod mit mock"""
        mock_input.side_effect = ['1', '2', '3', '4']

        geheimcode = self.codierer.lege_geheim_code_fest()

        assert mock_input.call_count == 4
        assert geheimcode is not None
        assert isinstance(geheimcode, Farbcode)
        assert len(geheimcode.code) == 4

        # prüft ob print aufgerufen
        assert mock_print.called

    @patch('builtins.input')
    @patch('builtins.print')
    def test_lege_geheim_code_fest_mit_eingabe(self, mock_print, mock_input):
        """komplette eingabe"""
        mock_input.side_effect = ['1', '3', '2', '4']

        geheimcode = self.codierer.lege_geheim_code_fest()

        assert geheimcode is not None
        assert isinstance(geheimcode, Farbcode)
        assert len(geheimcode.code) == 4

        assert geheimcode.code[0] == Farbe.ROT
        assert geheimcode.code[1] == Farbe.GELB
        assert geheimcode.code[2] == Farbe.GRUEN
        assert geheimcode.code[3] == Farbe.BLAU

        # prüft ob geheim code gespeichert
        assert self.codierer.geheim_code == geheimcode

    @patch('builtins.input')
    @patch('builtins.print')
    def test_lege_geheim_code_fest_ungueltige_eingabe(self, mock_print, mock_input):
        """ungültige eingaben"""
        # ungültig -> 9, dann gültig
        mock_input.side_effect = ['9', '1', '0', '2', '-1', '3', 'abc', '4']

        geheimcode = self.codierer.lege_geheim_code_fest()

        assert geheimcode is not None
        assert len(geheimcode.code) == 4

        # prüft ob warnung ausgegeben
        assert mock_print.called

    @patch('builtins.input')
    def test_bewerte_rater_versuch_ohne_geheimcode(self, mock_input):
        mock_input.side_effect = ['0', '0']

        versuch = Farbcode(Farbe.ROT, Farbe.GRUEN, Farbe.GELB, Farbe.BLAU)

        self.codierer.geheim_code = Farbcode(Farbe.ROT, Farbe.GRUEN, Farbe.GELB, Farbe.BLAU)
        bewertung = self.codierer.bewerte_rater_versuch(versuch)
        assert bewertung is not None

    @patch('builtins.input')
    @patch('builtins.print')
    def test_bewerte_rater_versuch(self, mock_print, mock_input):
        """komplette Bewertung"""
        self.codierer.geheim_code = Farbcode(Farbe.ROT, Farbe.GRUEN,
                                             Farbe.GELB, Farbe.BLAU)

        versuch = Farbcode(Farbe.ROT, Farbe.BLAU, Farbe.GRUEN, Farbe.WEISS)

        mock_input.side_effect = ['2', '1']  # 2 schwarz, 1 weiss

        bewertung = self.codierer.bewerte_rater_versuch(versuch)

        assert isinstance(bewertung, RueckmeldungCode)
        assert bewertung.schwarz_anz == 2
        assert bewertung.weiss_anz == 1

        assert mock_print.called

    @patch('builtins.input')
    @patch('builtins.print')
    def test_bewerte_rater_versuch_ungueltige_eingabe(self, mock_print, mock_input):
        """ungültige Bewertung"""
        self.codierer.geheim_code = Farbcode(Farbe.ROT, Farbe.GRUEN,
                                             Farbe.GELB, Farbe.BLAU)
        versuch = Farbcode(Farbe.ROT, Farbe.GRUEN, Farbe.GELB, Farbe.BLAU)

        # erste frage -> wie viele schwarze pins
        # 5 -> zu hoch -> fragt wieder
        # 2 -> gültig
        # zweite frage -> wie viele weisse pins
        # -1 -> zu niedrif -> fragt wieder
        # 4 -> gültig aber insgesamtzahl überschrittem
        # 3 -> gültig aber insgesamtzahl überschritten
        # 0 -> gültig
        mock_input.side_effect = ['5', '2', '-1', '4', '3', '0']

        bewertung = self.codierer.bewerte_rater_versuch(versuch)

        assert bewertung.schwarz_anz == 2
        assert bewertung.weiss_anz == 0

        assert mock_print.called

    def test_setze_parameter(self):
        self.codierer.steck_plaetze = 7
        self.codierer.farbe_anzahl = 8
        assert self.codierer.steck_plaetze == 7
        assert self.codierer.farbe_anzahl == 8

    @patch('builtins.input')
    @patch('builtins.print')
    def test_mit_unterschiedlichen_steckplaetzen(self, mock_print, mock_input):
       # 5 Steckplätzen -supersuperhirn
        codierer5 = MenschCodierer(steck_plaetze=5, farbe_anzahl=8)

        mock_input.side_effect = ['1', '2', '3', '4', '5']

        geheimcode = codierer5.lege_geheim_code_fest()
        assert len(geheimcode.code) == 5

    @patch('builtins.input')
    @patch('builtins.print')
    def test_bewertung_mit_maximum(self, mock_print, mock_input):
        """bewertung mit maximaler anzahl"""
        self.codierer.geheim_code = Farbcode(Farbe.ROT, Farbe.GRUEN,
                                             Farbe.GELB, Farbe.BLAU)
        versuch = Farbcode(Farbe.ROT, Farbe.GRUEN, Farbe.GELB, Farbe.BLAU)

        # alles richtig
        mock_input.side_effect = ['4', '0']

        bewertung = self.codierer.bewerte_rater_versuch(versuch)

        assert bewertung.schwarz_anz == 4
        assert bewertung.weiss_anz == 0

    @patch('builtins.input')
    @patch('builtins.print')
    def test_bewertung_mit_minimum(self, mock_print, mock_input):
        """bewertung mit minimaler anzahl"""
        self.codierer.geheim_code = Farbcode(Farbe.ROT, Farbe.GRUEN,
                                             Farbe.GELB, Farbe.BLAU)
        versuch = Farbcode(Farbe.WEISS, Farbe.SCHWARZ, Farbe.WEISS, Farbe.SCHWARZ)

        # alles falsch
        mock_input.side_effect = ['0', '0']

        bewertung = self.codierer.bewerte_rater_versuch(versuch)

        assert bewertung.schwarz_anz == 0
        assert bewertung.weiss_anz == 0


if __name__ == '__main__':
    pytest.main([__file__, '-v', '-s'])  # -s zeigt print Ausgaben