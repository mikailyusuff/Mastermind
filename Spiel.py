from Spiellogik.Farbe import Farbe

class RueckmeldungCode:
    def __init__(self, schwarz_anz, weiss_anz, max_positionen=4):
        self.schwarz_anz = schwarz_anz
        self.weiss_anz = weiss_anz
        self.max_positionen = max_positionen
        self.code = self.generate_feedback()

    def generate_feedback(self):
        feedback_list = []
        feedback_list.extend([Farbe.SCHWARZ] * self.schwarz_anz)
        feedback_list.extend([Farbe.WEISS] * self.weiss_anz)

        leere_positionen = self.max_positionen - self.schwarz_anz - self.weiss_anz
        feedback_list.extend([None] * leere_positionen)
        return feedback_list

    def __getitem__(self, index):
        return self.code[index]

    def __setitem__(self, index:int, value: Farbe):
        self.code[index] = value

    def __str__(self):
        feedback =[]
        for c in self.code:
            if c is None:
                feedback.append("GRAU")
            else:
                feedback.append(c.name)

        return "[" + ", ".join(feedback) + "]"


