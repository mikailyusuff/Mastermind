from Spiellogik.Farbcode import Farbcode
from Spiellogik.Rater import Rater
from Spiellogik.RueckmeldungCode import RueckmeldungCode
from Spiellogik.Algorithmus import Algorithmus


class ComputerRater(Rater):
    versuche = []
    
    def __init__(self, sprache, algorithmus: Algorithmus, steck_plaetze=4, farbe_anzahl=6):
        self.algorithmus = algorithmus #jeder ComputerRater hat einen Algorithmus
        self.steck_plaetze = steck_plaetze
        self.farbe_anzahl = farbe_anzahl
        self.sprache = sprache

    def code_herausfinden(self, rueckmeldung: RueckmeldungCode) -> Farbcode:
        if rueckmeldung:
            print(self.sprache.t("rueckmeldung", rueckmeldung = rueckmeldung))


        geratener_farbcode = self.algorithmus.raten(rueckmeldung, self.steck_plaetze, self.farbe_anzahl) #der Farbcode der vom Algorithmus kommt
        print(self.sprache.t("pc_geratener_farbcode", geratener_farbcode=geratener_farbcode))

        print(self.sprache.t("versuch_speichern"))
        return geratener_farbcode


    
