from Spiellogik.Codierer import Codierer
from Spiellogik.Farbcode import Farbcode
from Spiellogik.RueckmeldungCode import RueckmeldungCode
from Spiellogik.Farbe import Farbe
from Netzwerk.RemoteService import RemoteHTTPService


class RemoteCodierer(Codierer):

    def __init__(self, sprache, remote_service: RemoteHTTPService,
                 steck_plaetze: int, farbe_anzahl: int):

        super().__init__()
        self._is_remote = True
        self.remote_service = remote_service
        self.steck_plaetze = steck_plaetze
        self.farbe_anzahl = farbe_anzahl
        self.sprache = sprache
        self.game_id = None


    def farbcode_zu_zahlen(self, farbcode: Farbcode) -> list:
        #wandelt farbcode als liste mit entsprechende zahlen
        zahlen = []
        for i in range(farbcode.anzahl):
            farbe = farbcode[i]

            for num in range(1, self.farbe_anzahl + 1):
                if farbe == list(Farbe)[num - 1]:
                    zahlen.append(num)
                    break
            else:
                zahlen.append(9)  #grau
        return zahlen

        #[ROT, BLAU, GELB, WEISS]
        #if rot == list(Farbe[0]) -> ROT
        #zahlen = [1] ...

    def zahlen_zu_farbcode(self, zahlen: list) -> Farbcode:
        #wandelt zahlen zu farbcode
        farben = []
        for num in zahlen:
            if 1 <= num <= self.farbe_anzahl:
                farben.append(list(Farbe)[num - 1])
            else:
                farben.append(Farbe.GRAU)  #default
        return Farbcode(*farben)


    def lege_geheim_code_fest(self) -> Farbcode:
        if self.sprache:
            print(self.sprache.t("remote_verbindung_herstellen"))
        else:
            print("Verbindung zum Remote-Server herstellen...")

        try:
            #step1- start spiel in server
            response = self.remote_service.start_neues_spiel(
                game_id=0,
                gamerid="remote codierer",
                positions=self.steck_plaetze,
                colors=self.farbe_anzahl
            )

            #step2- speicher gameid
            self.game_id = str(response["gameid"])

            if self.sprache:
                print(self.sprache.t("remote_spiel_gestartet", id=self.game_id))
            else:
                print(f"Remotespiel gestartet mit ID: {self.game_id}")

            #tmp default farben als geheimcode
            tmp_farben = [Farbe.GRAU] * self.steck_plaetze
            self.geheim_code = Farbcode(*tmp_farben)

            return self.geheim_code

        except Exception as e:
            error_msg = str(e)
            print(f"exception: {error_msg}")
            print(f"exception type: {type(e).__name__}")

            if self.sprache:
                print(self.sprache.t("remote_fehler", error=str(e)))
            else:
                print(f"Remotefehler: {e}")


    def bewerte_rater_versuch(self, versuch: Farbcode) -> RueckmeldungCode:
        #schickt rateversuch
        if not self.game_id:
            raise RuntimeError("Spiel noch nicht gestartet.")

        try:
            #step1- farbcode zu zahlen für json
            versuch_als_zahlen = self.farbcode_zu_zahlen(versuch)

            versuch_als_zahlen_str = "".join(map(str, versuch_als_zahlen)) #verändert bei Netzwerktest, Komma entfernt

            #step2- send an server
            response = self.remote_service.send_rateversuch(
                game_id=self.game_id,
                gamerid = "remote codierer",
                positions=self.steck_plaetze,
                colors=self.farbe_anzahl,
                versuch=versuch_als_zahlen_str
            )

            print(f"testing-Server response: {response}")

            feedback_str = response.get("value", "")
            print(f"testing-Feedback string: {feedback_str}")

            if not response.get("valid", True):
                message = response.get("message", "Unbekannter Fehler")
                raise RuntimeError(f"Inkonsistentes Feedback: {message}")

            #step3- extrahiere feedback als zahlen
            if "," in feedback_str:
                feedback_zahlen = [int(x.strip()) for x in feedback_str.split(",") if x.strip()]
            else:
                feedback_zahlen = [int(ch) for ch in feedback_str if ch.isdigit()]
            #feedback_zahlen = response.get("value", [])

            #step4- feedback als 2=schwarz, 1=weiß, 0=nichts
            schwarz = feedback_zahlen.count(8)
            weiss = feedback_zahlen.count(7)

            #step5- rückmeldung erstellen
            return RueckmeldungCode(schwarz, weiss, self.steck_plaetze)

        except Exception as e:
            if self.sprache:
                print(self.sprache.t("remote_bewertung_fehler", error=str(e)))
            else:
                print(f"Remote-Bewertungsfehler: {e}")


    def get_geheimcode(self) -> Farbcode:
        #gibt tmp geheimcode
        return self.geheim_code