from Spiellogik.Farbe import Farbe


class Farbcode:

    def __init__(self, *farben) :
        self.code = list(farben)
        self.anzahl = len(farben)

    def __getitem__(self, index:int) -> Farbe:
        return self.code[index]

    def get_index(self, item:Farbe) -> int:
        return self.code.index(item)

    def __setitem__(self, index:int, value:Farbe):
        self.code[index] = value

    def __str__(self):
        farbcode =[]
        for c in self.code:
            if c is None:
                farbcode.append("GRAU")
            else:
                farbcode.append(c.name)

        return "[" + ", ".join(farbcode) + "]"






