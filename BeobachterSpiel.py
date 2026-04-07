# Klasse
class Anleitung:

    def __init__(self, regeln):
        self.regeln = regeln


    @property
    def handbuch(self):
        return 'Platzhalter für Regeln'

    def regeln_display(self):
        return self.handbuch


beispiel = Anleitung('A')
print(beispiel.regeln_display())