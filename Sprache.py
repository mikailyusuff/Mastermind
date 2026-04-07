from abc import ABC,abstractmethod
import numpy as np
import keyboard
from Spiellogik.Codierer import Codierer
from Spiellogik.ComputerCodierer import ComputerCodierer
from Spiellogik.ComputerRater import ComputerRater
from Spiellogik.Rater import Rater
from Spiellogik.Zug import Zug
from Spiellogik.RueckmeldungCode import RueckmeldungCode


class Spiel(ABC):

    def __init__(self,steck_plaetz,farbe_anzahl,codierer: Codierer,rater: Rater,anleitung,sprache):
        """
        :param steck_plaetz: Anzahl der Steckplätze für den Farbcode.
        :param farbe_anzahl: Anzahl der Farben für den Farbcode
        :param codierer: Spielrolle, die die Rückmeldung zum gegebenen Farbcode liefert.
        :param rater: Spielrolle, die eine Schätzung für den zu erratenden Farbcode abgibt.
        :param anleitung: Anleitung zum Spiel.
        :param sprache: Sprache des Spiels.
        """
        self._steck_plaetz = steck_plaetz
        self._farbe_anzahl = farbe_anzahl
        self._codierer = codierer
        self._rater = rater
        self._max_versuche = 10 # Maximale Anzahl an Versuchen
        self._zug_list = [] # Liste von Zügen
        self._anleitung = anleitung
        self._sprache = sprache
        self.rater_gewonnen = False
        self.letztes_feedback = None
        self.versuch_nummer = 0

    @property
    def max_versuche(self):
        return self._max_versuche

    @property
    @abstractmethod
    def steck_plaetz(self):
        pass

    @property
    @abstractmethod
    def farbe_anzahl(self):
        pass

    @property
    def codierer(self):
        return self._codierer

    @property
    def rater(self):
        return self._rater

    @property
    def anleitung(self):
        None

    @property
    def sprache(self):
        None


    def spielen(self):
        #print("SUPERHIRN")

        # step 1: codierer legt geheimcode fest
        
        #geheimcode = self.geheimcode_festlegen()

        #print(f"testing- geheimcode: {geheimcode}")

        #letztes_feedback = None


        # step 2: rater ratet code
        #print("\nstep 2- Rater versucht Code zu raten...")

        #for versuch_nr in range(1, self.max_versuche+1):
            '''print(f"\n--- Versuch {versuch_nr}/{self.max_versuche} ---")

            print("Machen Sie ein Versuch! ")
            print("1=ROT, 2=GRÜN, 3=GELB, 4=BLAU, 5=ORANGE, 6=BRAUN, 7=WEIß, 8=SCHWARZ")

            beobachter_modus_on = isinstance(self.codierer, ComputerCodierer) and isinstance(self.rater, ComputerRater)

            # rateversuch eingeben
            if beobachter_modus_on:
                self.codierer.versuch_delay(2)

            versuch = self.rater.code_herausfinden(letztes_feedback)
            #print(f"Dein Versuch: {versuch}")
            # bewertung holen
            feedback = self.codierer.bewerte_rater_versuch(versuch)
            print(f"Bewertung: {feedback}")

            letztes_feedback = feedback

            neuer_zug = Zug(versuch, feedback)
            self._zug_list.append(neuer_zug)

            # prüfen ob gewonnen
            if feedback.schwarz_anz == self.steck_plaetz:
                print("\nGEWONNEN!")
                print(f"Du hast die richtige Code in {versuch_nr} Versuchen erraten!")
                print(f"Geheimcode war: {geheimcode}")
                self.rater_gewonnen = True

                print("\nSpielverlauf:")
                for i, zug in enumerate(self._zug_list, 1):
                    print(f"Versuch {i}: {zug.farbcode} -> {zug.rueckmeldung_code}")

                return True

        print("\nVERLOREN!")
        print(f"Die Geheimcode war: {geheimcode}")
        self.rater_gewonnen = False

        print("\nSpielverlauf:")
        for i, zug in enumerate(self._zug_list, 1):
            print(f"Versuch {i}: {zug.farbcode} -> {zug.rueckmeldung_code}")
        return False'''


    def geheimcode_festlegen(self):
        print("Spiel für GUI beginnt")
        print("1=ROT, 2=GRÜN, 3=GELB, 4=BLAU, 5=ORANGE, 6=BRAUN, 7=WEIß, 8=SCHWARZ")
        print("\nstep 1- Codierer legt Geheimcode fest...")
        geheimcode = self.codierer.lege_geheim_code_fest()
        print(f"testing- geheimcode: {geheimcode}")

        letztes_feedback = None
        return geheimcode
    
    def code_raten(self, letztes_feedback):
        print("Spiel für GUI beginnt")
        print("\nstep 2- Rater versucht Code zu raten...")

        for versuch_nr in range(1, self.max_versuche+1):
            print(f"\n--- Versuch {versuch_nr}/{self.max_versuche} ---")

            print("Machen Sie ein Versuch! ")
            print("1=ROT, 2=GRÜN, 3=GELB, 4=BLAU, 5=ORANGE, 6=BRAUN, 7=WEIß, 8=SCHWARZ")

            beobachter_modus_on = isinstance(self.codierer, ComputerCodierer) and isinstance(self.rater, ComputerRater)

            # rateversuch eingeben
            if beobachter_modus_on:
                self.codierer.versuch_delay(2)

            if letztes_feedback is None:
                letztes_feedback = RueckmeldungCode(0,0)
            versuch = self.rater.code_herausfinden(letztes_feedback)
            self.versuch_nummer = versuch_nr
        return versuch
    

    def versuch_bewerten(self, versuch):
        feedback = self.codierer.bewerte_rater_versuch(versuch)
        print(f"Bewertung: {feedback}")

        letztes_feedback = feedback

        neuer_zug = Zug(versuch, feedback)
        self._zug_list.append(neuer_zug)
        return feedback

    def pruefen_ob_gewonnen(self, feedback, versuch_nr, geheimcode):
        # prüfen ob gewonnen
            if feedback.schwarz_anz == self.steck_plaetz:
                print("\nGEWONNEN!")
                print(f"Du hast die richtige Code in {versuch_nr} Versuchen erraten!")
                print(f"Geheimcode war: {geheimcode}")
                self.rater_gewonnen = True

                print("\nSpielverlauf:")
                for i, zug in enumerate(self._zug_list, 1):
                    print(f"Versuch {i}: {zug.farbcode} -> {zug.rueckmeldung_code}")

                return True
            print("\nVERLOREN!")
            print(f"Die Geheimcode war: {geheimcode}")
            self.rater_gewonnen = False

            print("\nSpielverlauf:")
            for i, zug in enumerate(self._zug_list, 1):
                print(f"Versuch {i}: {zug.farbcode} -> {zug.rueckmeldung_code}")
            return False


    @property
    def _alle_zuege(self):
        return self._zug_list

    @farbe_anzahl.setter
    def farbe_anzahl(self, value):
        self._farbe_anzahl = value


class SuperHirn(Spiel):

    @property
    def steck_plaetz(self):
        """
        In dem Modus Superhirn gibt es
        insgesamt vier gesteckte Plätz
        :return: 4
        """
        return 4

    @property
    def farbe_anzahl(self):
        """
        In dem Modus Superhirn steht es
        sechs Farben zur Verfügung
        :return: 6
        """
        return 6



class SuperSuperHirn(Spiel):

    @property
    def steck_plaetz(self):
        """
        In dem Modus Superhirn gibt es
        insgesamt fünf gesteckte Plätz
        :return: 5
        """
        return 5

    @property
    def farbe_anzahl(self):
        """
        In dem Modus Superhirn steht es
        acht Farben zur Verfügung
        :return: 8
        """
        return 8


