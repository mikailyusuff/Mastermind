from translate import Translator
from abc import ABC, abstractmethod


class Sprache(ABC):

        def __init__(self, lang="de"):
        self.lang = lang

        # self.text, alle Aussagen in Spiellogik Klassen
        self.text = {
            "de": {
                "title": "SUPERHIRN",
                "choose_mode": "Welchen Spielmodus wollen Sie?",
                "choose_12": "Wähle (1 oder 2): ",
                "which_role": "Welche Rolle wollen Sie?",
                "rater": "1. Rater",
                "coder": "2. Codierer",
                "versuch_speichern": " Versuch gespeichert",
                "geheim_code_speichern": " Geheimcode gespeichert",
                "geheim_code_festlegen": " step 1- Codierer legt Geheimcode fest...",
                "farben": "1=ROT, 2=GRÜN, 3=GELB, 4=BLAU, 5=ORANGE, 6=BRAUN, 7=WEIß, 8=SCHWARZ",
                "rater_versucht_code_raten": "step 2- Rater versucht Code zu raten...",
                "rolle_auswaehlen": "Welche Rolle wollen Sie",
                "Gewonnen": "GEWONNEN",
                "Verloren": "VERLOREN",
                "machen_Sie_ein_versuch": "Machen Sie ein Versuch!",
                "won_detail": "Du hast den richtigen Code in {versuche} Versuchen erraten!",
                "secret_was": "Geheimcode war: {code}",
                "try_header": "\n--- Versuch {aktuell}/{max} ---",
                "rating": "Bewertung: {feedback}",
                "dein_versuch": "Dein Versuch: {versuch}",
                "ask_color": "Farbe {nr}: ",
                "number_range": "Zahl muss zwischen 1 und {max} sein!",
                "self_geheim_code": "Code: {self.geheim_code}",
                "secret_code": "Geheimcode: {code}",
                "guess": "\nRateversuch: {guess}",
                "ask_black_pins": "Wie viele schwarze Pins (0-{max}): ",
                "black_pins_wrong": "Anzahl der schwarzen Pins wurde falsch angegeben!",
                "ask_white_pins": "Wie viele weiße Pins (0-{max}): ",
                "too_many_pins": "Insgesamt {sum} Pins sind mehr als {max}!",
                "enter_number": "Bitte Zahl eingeben!",
                "testing_geheimcode": "testing- geheimcode: {geheimcode}",
                "rueckmeldung": "Rueckmeldung ist {rueckmeldung}!",
                "zwischen_1_und_6_sein": "Zahl muss zwischen 1 und 6 sein!",
                "zwischen_1_und_8_sein": "Zahl muss zwischen 1 und 8 sein!",
                "zahl_eingeben": "Bitte Zahl eingeben"
            },
            "en": {
                "title": "MASTERMIND",
                "choose_mode": "Which game mode do you want?",
                "choose_12": "Choose (1 or 2): ",
                "which_role": "Which role do you want?",
                "rater": "1. Guesser",
                "coder": "2. Codemaker",
                "versuch_speichern": "Attempt saved",
                "geheim_code_speichern": " Secret code stored",
                "geheim_code_festlegen": "Coder sets a secret code",
                "farben": "1=RED, 2=GREEN, 3=YELLOW, 4=BLUE, 5=ORANGE, 6=BROWN, 7=WHITE, 8=BLACK",
                "rater_versucht_code_raten" : "Step 2 - Rater attempts to guess code",
                "rolle_auswaehlen": "What role do you want?",
                "Gewonnen": "WON",
                "Verloren": "LOST",
                "machen_Sie_ein_versuch": "Give it a try",
                "won_detail": "You guessed the correct code in {versuche} attempts!",
                "secret_was": "The secret code was: {code}",
                "try_header": "\n--- Attempt {aktuell}/{max} ---",
                "rating": "Rating: {feedback}",
                "dein_versuch": "Your attemp: {versuch}",
                "ask_color": "Color {nr}: ",
                "number_range": "Number must be between 1 and {max}!",
                "self_geheim_code": "Code: {self.geheim_code}",
                "secret_code": "Secret code: {code}",
                "guess": "\nGuess: {guess}",
                "ask_black_pins": "How many black pins (0-{max}): ",
                "black_pins_wrong": "The number of black pins was given incorrectly!",
                "ask_white_pins": "How many white pins (0-{max}): ",
                "too_many_pins": "Total number of pins {sum} is more than {max}!",
                "enter_number": "Please enter a number!",
                "testing_geheimcode": "testing secret code: {geheimcode}",
                "rueckmeldung": "Feedback: {rueckmeldung}",
                "zwischen_1_und_6_sein": "The number must be between 1 and 6.",
                "zwischen_1_und_8_sein": "The number must be between 1 and 8.",
                "zahl_eingeben": "Please enter a number"
            }
        }

    # Übersetzt einen Textschlüssel anhand der aktuellen Sprache (Standard: Deutsch)
    def t(self, key, **kwargs):
        lang_map = self.text.get(self.lang, self.text["de"])
        text = lang_map.get(key, key)
        return text.format(**kwargs)


