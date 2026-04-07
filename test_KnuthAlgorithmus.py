from Spiellogik.ComputerCodierer import ComputerCodierer
from Spiellogik.MenschCodierer import MenschCodierer
#from Spiellogik.Spiel import SuperHirn, SuperSuperHirn
from Spiellogik.MenschRater import MenschRater
from Spiellogik.Anleitung import Anleitung
from Spiellogik.Sprache import Sprache
from Spiellogik.Algorithmus import KnuthAlgorithmus, SimplerAlgorithmus
from Spiellogik.ComputerRater import ComputerRater
from Netzwerk.RemoteService import RemoteHTTPService
from Netzwerk.RemoteCodierer import RemoteCodierer
from Spiellogik.Spiel_fuer_gui import Spiel, SuperHirn, SuperSuperHirn

def main():
    anleitung = Anleitung("")
    sprache = Sprache("de")

    simpler_algo = SimplerAlgorithmus()
    knuth_algo = KnuthAlgorithmus()

    print("SUPERHIRN")
    print(sprache.t("choose_mode"))
    print("1. SuperHirn")
    print("2. SuperSuperHirn")

    spiel_choice = input(sprache.t("choose_12"))

    print("\nWelche Rolle wollen Sie?")
    print("1. Rater")
    print("2. Codierer")
    print("3. Beobachter")

    rolle_choice = input("Wähle (1, 2 oder 3): ")

    if spiel_choice == "1": #superhirn
        params = {"steck": 4, "farben": 6, "versuche": 10, "name": "SuperHirn"}
    else:
        params = {"steck": 5, "farben": 8, "versuche": 10, "name": "SuperSuperHirn"}

    if rolle_choice == "1": #rater
        rater = MenschRater(sprache, steck_plaetze=params["steck"], farbe_anzahl=params["farben"])

        print("\nWollen Sie lokal oder remote spielen?")
        print("1. Lokal (gegen Computer-Codierer)")
        print("2. Remote (gegen Remote-Server)")

        ort_choice = input(sprache.t("choose_12"))

        if ort_choice == "1": #lokale codierer
            codierer = ComputerCodierer(sprache, steck_plaetze=params["steck"], farbe_anzahl=params["farben"])

        else: #remote codierer
            ip = input("IP-Adresse des Servers: ")
            port = input("Port des Servers: ")

            try:
                port = int(port)
                print(f"testing: Versuche Verbindung zu http://{ip}:{port}...")

                remote = RemoteHTTPService(ip, port)

                codierer = RemoteCodierer(sprache, remote, steck_plaetze=params["steck"], farbe_anzahl=params["farben"])

                print(f"verbindung zu {ip}:{port} erfolgreich")

            except Exception as e:
                print(f"Fehler bei Verbindung zu Server: {e}")


    elif rolle_choice == "2": #codierer
        print("\nWelchen Algorithmus wollen Sie?")
        print("1. Knuth Algorithmus (schwer)")
        print("2. Simpler Algorithmus (mittel)")

        algo_choice = input("Wähle (1 oder 2): ")

        if algo_choice == "1": #knuth
            codierer = MenschCodierer(sprache, steck_plaetze=params["steck"], farbe_anzahl=params["farben"])
            rater = ComputerRater(sprache, knuth_algo, steck_plaetze=params["steck"], farbe_anzahl=params["farben"])
        else: #simple
            codierer = MenschCodierer(sprache, steck_plaetze=params["steck"], farbe_anzahl=params["farben"])
            rater = ComputerRater(sprache, simpler_algo, steck_plaetze=params["steck"], farbe_anzahl=params["farben"])

    else: #beobachter
        print("\nWelchen Algorithmus wollen Sie für Codierer?")
        print("1. Knuth Algorithmus (schwer)")
        print("2. Simpler Algorithmus (mittel)")

        algo_choice = input("Wähle (1 oder 2): ")

        if algo_choice == "1":  # knuth
            codierer = ComputerCodierer(sprache, steck_plaetze=params["steck"], farbe_anzahl=params["farben"])
            rater = ComputerRater(sprache, knuth_algo, steck_plaetze=params["steck"], farbe_anzahl=params["farben"])
        else:  # simple
            codierer = ComputerCodierer(sprache, steck_plaetze=params["steck"], farbe_anzahl=params["farben"])
            rater = ComputerRater(sprache, simpler_algo, steck_plaetze=params["steck"], farbe_anzahl=params["farben"])

    if spiel_choice == "1":
        spiel = SuperHirn(4, 6, codierer, rater, anleitung, sprache)
    else:
        spiel = SuperSuperHirn(5, 8, codierer, rater, anleitung, sprache)



    #spiel.spielen()
    #Spiel startet
    geheimcode = spiel.geheimcode_festlegen()
    letztes_feedback = spiel.letztes_feedback
    versuch = spiel.code_raten(letztes_feedback)
    feedback = spiel.versuch_bewerten(versuch)
    versuch_nr = spiel.versuch_nummer
    spiel.pruefen_ob_gewonnen(feedback, versuch_nr, geheimcode)



if __name__ == "__main__":
    main()
    