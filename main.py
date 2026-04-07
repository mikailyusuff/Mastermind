class Zug:

    def __init__(self, farbcode, rueckmeldung_code):
        """
        Zug Objekt, der Farbcode von Codierer &
        Rückmeldungcode von Rater enthält.
        :param farbcode: Schätzung von Rater
        :param rueckmeldung_code: Bewertung von Codierer
        """
        self._farbcode = farbcode
        self._rueckmeldung_code = rueckmeldung_code

    @property
    def farbcode(self):
        return self._farbcode

    @property
    def rueckmeldung_code(self):
        return self._rueckmeldung_code