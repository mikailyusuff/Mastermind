import random
import time
from Spiellogik.Codierer import Codierer
from Spiellogik.Farbcode import Farbcode
from Spiellogik.Farbe import Farbe
from Spiellogik.RueckmeldungCode import RueckmeldungCode

class ComputerCodierer(Codierer):
    def __init__(self, sprache, algorithmus=None, steck_plaetze=5, farbe_anzahl=6):
        super().__init__()
        self.algorithmus = algorithmus
        self.steck_plaetze = steck_plaetze
        self.farbe_anzahl = farbe_anzahl
        self.geheim_code = None
        self.sprache = sprache

    def lege_geheim_code_fest(self) -> Farbcode:
        """wählt random ein geheim code"""
        farben = list(Farbe)[:self.farbe_anzahl]
        code_farben = random.choices(farben, k=self.steck_plaetze)
        self.geheim_code = Farbcode(*code_farben)
        return self.geheim_code

    def bewerte_rater_versuch(self, gegebene_farbcode: Farbcode) -> RueckmeldungCode:
        if len(gegebene_farbcode.code) != self.steck_plaetze:
            raise ValueError(self.sprache.t("wrong_guess_length", expected=self.steck_plaetze,actual=len(gegebene_farbcode.code)
            ))

        geheim = list(self.geheim_code.code)
        guess = list(gegebene_farbcode.code)

        schwarz_anz = 0
        weiss_anz = 0

        for i in range(self.steck_plaetze):
            if guess[i] == geheim[i]:
                schwarz_anz += 1
                guess[i] = None #bewertet
                geheim[i] = None #bewertet

        for i in range(self.steck_plaetze):
            if guess[i] is not None: #noch nicht bewertet
                if guess[i] in geheim:
                    weiss_anz += 1
                    index = geheim.index(guess[i])
                    geheim[index] = None

        bewertung = RueckmeldungCode(schwarz_anz, weiss_anz, self.steck_plaetze)
        return bewertung

    def versuch_delay(self, sekunden:float=0):
        time.sleep(sekunden)

    def algorithmus_waehlen(self) -> bool:
        return self.algorithmus is not None



