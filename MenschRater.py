from Spiellogik.Codierer import Codierer
from Spiellogik.Farbcode import Farbcode
from Spiellogik.Farbe import Farbe
from Spiellogik.RueckmeldungCode import RueckmeldungCode
from Spiellogik.Farbcode import Farbcode


class MenschCodierer(Codierer):

    def __init__(self,sprache, steck_plaetze=4, farbe_anzahl=6):
        super().__init__()
        self.steck_plaetze = steck_plaetze
        self.farbe_anzahl = farbe_anzahl
        self.geheim_code = None
        self.sprache = sprache


    def lege_geheim_code_fest(self) -> Farbcode:
        code = []
        for i in range(self.steck_plaetze):
            while True:
                try:
                    num = int(input(self.sprache.t("ask_color", nr=i + 1)))
                    if 1 <= num <= self.farbe_anzahl:
                        farbe = list(Farbe)[num - 1]  # Umwandlung Nummer -> Farbe
                        code.append(farbe)
                        break
                    else:
                        print(self.sprache.t("number_range", max=self.farbe_anzahl))
                except ValueError:
                    print(self.sprache.t("zahl_eingeben"))

        self.geheim_code = Farbcode(*code)
        print(self.sprache.t("geheim_code_speichern"))
        print(self.sprache.t("self_geheim_code", geheimcode=self.geheim_code))
        return self.geheim_code

    def bewerte_rater_versuch(self, versuch: Farbcode) -> RueckmeldungCode:
        print(self.sprache.t("secret_code", code=self.geheim_code))
        print(self.sprache.t("guess", guess=versuch))


        
        while True:
            while True:
                try:
                    schwarz_anz = int(input(self.sprache.t("ask_black_pins", max=self.steck_plaetze)))
                    if 0 <= schwarz_anz <= self.steck_plaetze:
                        break
                    else:
                        print(self.sprache.t("zahl_zwischen_1_steck_plaetze", steck_plaetze=self.steck_plaetze))
                        print("")
                except ValueError:
                    print(self.sprache.t("zahl_eingeben"))
            while  True:
                try:
                    weiss_anz = int(input(self.sprache.t("ask_white_pins", max=self.steck_plaetze)))
                    if 0 <= weiss_anz <= self.steck_plaetze:
                        if schwarz_anz + weiss_anz <= self.steck_plaetze:
                            break
                        else:
                            print(self.sprache.t("total_pins_error", sum=schwarz_anz + weiss_anz, max=self.steck_plaetze))
                    else:
                        print(self.sprache.t("number_range_max", max=self.steck_plaetze))
                except ValueError:
                    print(self.sprache.t("enter_number"))
            
            #wenn der Rückmeldung code nicht übereinstimmt mit dem geratenen Code muss nochmal eingegeben werden
            if (self.rueckmeldung_stimmt(versuch, schwarz_anz, weiss_anz)):
                break
            else:
                print("Rückmeldung stimmt nicht überein mit dem Rateversuch! Bitte richtige Rückmeldung eingeben")
        
    
        #real_bewertung = RueckmeldungCode(real_schwarz_anz, real_weiss_anz, self.steck_plaetze)
        rueckmeldungCode = RueckmeldungCode(schwarz_anz, weiss_anz, self.steck_plaetze)
        
        return rueckmeldungCode
    
    #check ob die Rückmeldung richtig ist
    def rueckmeldung_stimmt(self, versuch: Farbcode, schwarz_anz, weiss_anz):

        real_geheim = list(self.geheim_code.code)
        real_guess = list(versuch.code)
        real_schwarz_anz = 0
        real_weiss_anz = 0

        for i in range(self.steck_plaetze):
            if real_guess[i] == real_geheim[i]:
                real_schwarz_anz += 1
                real_guess[i] = None #bewertet
                real_geheim[i] = None #bewertet

        for i in range(self.steck_plaetze):
            if real_guess[i] is not None: #noch nicht bewertet
                if real_guess[i] in real_geheim:
                    real_weiss_anz += 1
                    index = real_geheim.index(real_guess[i])
                    real_geheim[index] = None

        if real_schwarz_anz == schwarz_anz and real_weiss_anz == weiss_anz:
            return True
        else:
            return False