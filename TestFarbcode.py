import pytest
from unittest.mock import patch, MagicMock, call
import time
from ComputerCodierer import ComputerCodierer
from Farbcode import Farbcode
from Farbe import Farbe
from RueckmeldungCode import RueckmeldungCode


class TestComputerCodierer:

    def setup_method(self):
        """vor jedem Test aufgerufen"""
        self.codierer = ComputerCodierer()
        self.codierer_farben8 = ComputerCodierer(farbe_anzahl=8)
        self.codierer_steck5 = ComputerCodierer(steck_plaetze=5, farbe_anzahl=6)
        self.codierer_mit_algo = ComputerCodierer(algorithmus="Knuth")


    def test_initialisierung(self):
        """Initialisierung der Klasse"""
        assert self.codierer.steck_plaetze == 5
        assert self.codierer.farbe_anzahl == 6
        assert self.codierer.geheim_code is None
        assert self.codierer.algorithmus is None

        assert self.codierer_farben8.farbe_anzahl == 8
        assert self.codierer_steck5.steck_plaetze == 5
        assert self.codierer_mit_algo.algorithmus == "Knuth"

    def test_algorithmus_waehlen(self):
        # ohne
        assert not self.codierer.algorithmus_waehlen()

        # mit
        assert self.codierer_mit_algo.algorithmus_waehlen()

    @patch('random.choices')
    def test_lege_geheim_code_fest(self, mock_choices):
        mock_farben = [Farbe.ROT, Farbe.GRUEN, Farbe.BLAU, Farbe.GELB, Farbe.ORANGE]
        mock_choices.return_value = mock_farben

        geheimcode = self.codierer.lege_geheim_code_fest()

        # prüft ob random.choices richtig aufgerufen
        mock_choices.assert_called_once()
        called_args = mock_choices.call_args
        assert len(called_args[0][0]) == 6  # farbenliste -> 1-6
        assert called_args[1]['k'] == 5  # 5 steckplätze

        assert geheimcode is not None
        assert isinstance(geheimcode, Farbcode)
        assert geheimcode.code == mock_farben

        # prüft dass code gespeichert ist
        assert self.codierer.geheim_code == geheimcode

    def test_lege_geheim_code_fest_standard(self):
        geheimcode = self.codierer.lege_geheim_code_fest()

        assert geheimcode is not None
        assert isinstance(geheimcode, Farbcode)
        assert len(geheimcode.code) == 5

        # alle farben in erlaubte bereich
        for farbe in geheimcode.code:
            assert farbe in list(Farbe)[:6]

    def test_lege_geheim_code_fest_steckplaetze_variation(self):
        # 4 Steckplätzen
        codierer4 = ComputerCodierer(steck_plaetze=4, farbe_anzahl=6)
        geheimcode4 = codierer4.lege_geheim_code_fest()
        assert len(geheimcode4.code) == 4

        # 6 Steckplätzen
        codierer6 = ComputerCodierer(steck_plaetze=6, farbe_anzahl=6)
        geheimcode6 = codierer6.lege_geheim_code_fest()
        assert len(geheimcode6.code) == 6

        # 8 Steckplätzen -möglich
        codierer8 = ComputerCodierer(steck_plaetze=8, farbe_anzahl=8)
        geheimcode8 = codierer8.lege_geheim_code_fest()
        assert len(geheimcode8.code) == 8

        # prüft farbebereich bei 8 steckplätzen
        for farbe in geheimcode8.code:
            assert farbe in list(Farbe)[:8]

    def test_lege_geheim_code_fest_farbe_anzahl_variation(self):
        # 3 farben
        codierer3 = ComputerCodierer(farbe_anzahl=3)
        geheimcode3 = codierer3.lege_geheim_code_fest()
        for farbe in geheimcode3.code:
            assert farbe in list(Farbe)[:3]

        # 8 farben
        codierer8 = ComputerCodierer(farbe_anzahl=8)
        geheimcode8 = codierer8.lege_geheim_code_fest()
        for farbe in geheimcode8.code:
            assert farbe in list(Farbe)[:8]

    def test_bewerte_rater_versuch_vollkommen_richtig(self):
        """komplett richtige rateversuchen"""
        self.codierer.geheim_code = Farbcode(
            Farbe.ROT, Farbe.GRUEN, Farbe.BLAU, Farbe.GELB, Farbe.ORANGE
        )

        # alles richtig
        versuch1 = Farbcode(Farbe.ROT, Farbe.GRUEN, Farbe.BLAU, Farbe.GELB, Farbe.ORANGE)
        bewertung1 = self.codierer.bewerte_rater_versuch(versuch1)

        assert bewertung1.schwarz_anz == 5
        assert bewertung1.weiss_anz == 0
        assert bewertung1.max_positionen == 5

        # 4 steckplätzen
        codierer4 = ComputerCodierer(steck_plaetze=4, farbe_anzahl=6)
        codierer4.geheim_code = Farbcode(Farbe.ROT, Farbe.GRUEN, Farbe.BLAU, Farbe.GELB)
        versuch4 = Farbcode(Farbe.ROT, Farbe.GRUEN, Farbe.BLAU, Farbe.GELB)
        bewertung4 = codierer4.bewerte_rater_versuch(versuch4)

        assert bewertung4.schwarz_anz == 4
        assert bewertung4.weiss_anz == 0
        assert bewertung4.max_positionen == 4

    def test_bewerte_rater_versuch_vollkommen_falsch(self):
        """komplett falsche rateversuchen"""
        self.codierer.geheim_code = Farbcode(
            Farbe.ROT, Farbe.GRUEN, Farbe.BLAU, Farbe.GELB, Farbe.ORANGE
        )

        # alles falsch
        versuch = Farbcode(Farbe.WEISS, Farbe.SCHWARZ, Farbe.WEISS, Farbe.SCHWARZ, Farbe.WEISS)
        bewertung = self.codierer.bewerte_rater_versuch(versuch)

        assert bewertung.schwarz_anz == 0
        assert bewertung.weiss_anz == 0

    def test_bewerte_rater_versuch_gemischt(self):
        """gemischte rateversuchen"""
        codierer4 = ComputerCodierer(steck_plaetze=4, farbe_anzahl=6)
        codierer4.geheim_code = Farbcode(Farbe.ROT, Farbe.GRUEN, Farbe.BLAU, Farbe.GELB)

        # 1 schwarz, 2 weiss
        versuch1 = Farbcode(Farbe.ROT, Farbe.BLAU, Farbe.GRUEN, Farbe.WEISS)
        bewertung1 = codierer4.bewerte_rater_versuch(versuch1)

        assert bewertung1.schwarz_anz == 1
        assert bewertung1.weiss_anz == 2

        # 2 schwarz, 1 weiss
        versuch2 = Farbcode(Farbe.ROT, Farbe.GRUEN, Farbe.ORANGE, Farbe.BLAU)
        bewertung2 = codierer4.bewerte_rater_versuch(versuch2)

        assert bewertung2.schwarz_anz == 2
        assert bewertung2.weiss_anz == 1

    def test_bewerte_rater_versuch_alle_duplikate(self):
        """alle Farben gleich"""
        self.codierer.geheim_code = Farbcode(
            Farbe.ROT, Farbe.ROT, Farbe.ROT, Farbe.ROT, Farbe.ROT
        )

        versuch = Farbcode(Farbe.ROT, Farbe.ROT, Farbe.ROT, Farbe.GRUEN, Farbe.GRUEN)
        bewertung = self.codierer.bewerte_rater_versuch(versuch)

        # 3 schwarz, 0 weiss
        assert bewertung.schwarz_anz == 3
        assert bewertung.weiss_anz == 0

    def test_bewerte_rater_versuch_fehlende_geheimcode(self):
        self.codierer.geheim_code = None

        versuch = Farbcode(Farbe.ROT, Farbe.GRUEN, Farbe.BLAU, Farbe.GELB, Farbe.ORANGE)

        with pytest.raises(AttributeError):
            self.codierer.bewerte_rater_versuch(versuch)

    def test_bewerte_rater_versuch_falsche_laenge(self):
        self.codierer.geheim_code = Farbcode(
            Farbe.ROT, Farbe.GRUEN, Farbe.BLAU, Farbe.GELB, Farbe.ORANGE
        )

        # versuch zu kurz -> 4 statt 5
        versuch = Farbcode(Farbe.ROT, Farbe.GRUEN, Farbe.BLAU, Farbe.GELB)

        with pytest.raises(ValueError) as exc_info:
            self.codierer.bewerte_rater_versuch(versuch)

        # versuch zu lang -> 6 statt 5
        versuch2 = Farbcode(Farbe.ROT, Farbe.GRUEN, Farbe.BLAU, Farbe.GELB,
                            Farbe.ORANGE, Farbe.BRAUN)

        with pytest.raises(ValueError) as exc_info2:
            self.codierer.bewerte_rater_versuch(versuch2)

    @patch('time.sleep')
    def test_versuch_delay(self, mock_sleep):
        self.codierer.versuch_delay(2.5)
        mock_sleep.assert_called_once_with(2.5)


    def test_bewertung_mit_unterschiedlichen_steckplaetzen(self):
        # 3 steckplätzen
        codierer3 = ComputerCodierer(steck_plaetze=3, farbe_anzahl=6)
        codierer3.geheim_code = Farbcode(Farbe.ROT, Farbe.GRUEN, Farbe.BLAU)

        versuch = Farbcode(Farbe.ROT, Farbe.BLAU, Farbe.GRUEN)
        bewertung = codierer3.bewerte_rater_versuch(versuch)

        assert bewertung.schwarz_anz == 1
        assert bewertung.weiss_anz == 2
        assert bewertung.max_positionen == 3

        # 8 steckplätzen
        codierer8 = ComputerCodierer(steck_plaetze=8, farbe_anzahl=8)
        codierer8.geheim_code = Farbcode(
            Farbe.ROT, Farbe.GRUEN, Farbe.BLAU, Farbe.GELB,
            Farbe.ORANGE, Farbe.BRAUN, Farbe.WEISS, Farbe.SCHWARZ
        )

        # komplett richtige versuch
        versuch8 = Farbcode(
            Farbe.ROT, Farbe.GRUEN, Farbe.BLAU, Farbe.GELB,
            Farbe.ORANGE, Farbe.BRAUN, Farbe.WEISS, Farbe.SCHWARZ
        )
        bewertung8 = codierer8.bewerte_rater_versuch(versuch8)

        assert bewertung8.schwarz_anz == 8
        assert bewertung8.weiss_anz == 0
        assert bewertung8.max_positionen == 8


    def test_farbe_anzahl_groesser_als_farbe_enum(self):
        """farbe_anzahl größer als verfügbare farben """
        # 8 farben in enum
        codierer = ComputerCodierer(farbe_anzahl=10)  # > 8

        geheimcode = codierer.lege_geheim_code_fest()
        for farbe in geheimcode.code:
            assert farbe in list(Farbe)

    def test_null_versuch_alle_gleiche_farben(self):
        codierer = ComputerCodierer(steck_plaetze=5, farbe_anzahl=6)
        codierer.geheim_code = Farbcode(
            Farbe.ROT, Farbe.ROT, Farbe.ROT, Farbe.ROT, Farbe.ROT
        )

        # alle gleiche farben
        versuch = Farbcode(Farbe.ROT, Farbe.ROT, Farbe.ROT, Farbe.ROT, Farbe.ROT)
        bewertung = codierer.bewerte_rater_versuch(versuch)

        assert bewertung.schwarz_anz == 5
        assert bewertung.weiss_anz == 0


class TestComputerCodiererIntegration:
    """Integration Tests für ComputerCodierer"""

    def test_kompletter_ablauf(self):
        """kompletten Ablauf"""
        codierer = ComputerCodierer(steck_plaetze=4, farbe_anzahl=6)

        # step 1 -> code festlegen
        geheimcode = codierer.lege_geheim_code_fest()
        assert geheimcode is not None
        assert len(geheimcode.code) == 4

        # step 2 -> versuch bewerten
        versuch = Farbcode(Farbe.ROT, Farbe.ROT, Farbe.ROT, Farbe.ROT)
        bewertung = codierer.bewerte_rater_versuch(versuch)

        assert bewertung is not None
        assert 0 <= bewertung.schwarz_anz <= 4
        assert 0 <= bewertung.weiss_anz <= 4
        assert bewertung.schwarz_anz + bewertung.weiss_anz <= 4

    def test_mehrere_bewertungen(self):
        codierer = ComputerCodierer(steck_plaetze=3, farbe_anzahl=6)
        codierer.geheim_code = Farbcode(Farbe.ROT, Farbe.GRUEN, Farbe.BLAU)

        # mehrere versuche
        versuche = [
            Farbcode(Farbe.ROT, Farbe.GRUEN, Farbe.BLAU),  # komplett richtig
            Farbcode(Farbe.ROT, Farbe.BLAU, Farbe.GRUEN),  # 1 schwarz, 2 weiss
            Farbcode(Farbe.WEISS, Farbe.WEISS, Farbe.WEISS),  # alles falsch
        ]

        erwartete_bewertungen = [
            (3, 0),  # 3 schwarz, 0 weiss
            (1, 2),  # 1 schwarz, 2 weiss
            (0, 0),  # 0 schwarz, 0 weiss
        ]

        for versuch, (erwartet_schwarz, erwartet_weiss) in zip(versuche, erwartete_bewertungen):
            bewertung = codierer.bewerte_rater_versuch(versuch)
            assert bewertung.schwarz_anz == erwartet_schwarz
            assert bewertung.weiss_anz == erwartet_weiss


if __name__ == '__main__':
    pytest.main([__file__, '-v'])