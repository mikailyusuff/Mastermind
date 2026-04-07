from Spiellogik.Farbcode import Farbcode
from Spiellogik.Rater import Rater
from Spiellogik.RueckmeldungCode import RueckmeldungCode
from Spiellogik.Farbe import Farbe


class MenschRater(Rater):
    def __init__(self,sprache, steck_plaetze=4, farbe_anzahl=6):
        self.steck_plaetze = steck_plaetze
        self.farbe_anzahl = farbe_anzahl
        self.versuche = []
        self.sprache = sprache

    def code_herausfinden(self, rueckmeldung: RueckmeldungCode) -> Farbcode:
        if rueckmeldung:
            print(self.sprache.t("rueckmeldung", rueckmeldung=rueckmeldung))
        code = []
        for i in range(self.steck_plaetze):
            while True:
                try:
                    num = int(input(self.sprache.t("ask_color", nr=i+1)))
                    if 1 <= num <= self.farbe_anzahl:
                        farbe = list(Farbe)[num - 1]
                        code.append(farbe)
                        break
                    else:
                        if self.farbe_anzahl == 6:
                            print(self.sprache.t("zwischen_1_und_6_sein"))
                        else:
                            print(self.sprache.t("zwischen_1_und_8_sein"))
                except ValueError:
                     print(self.sprache.t("zahl_eingeben"))

        self.versuche = Farbcode(*code)
        print(self.sprache.t("versuch_speichern"))
        return Farbcode(*code)
