class BeobachterSpiel:

    def __init__(self, spielLinks, spielRechts, codierer):
        """
        Der Modus Computer gegen Computer
        :param spielLinks:
        :param spielRechts:
        :param codierer:
        """
        self._spielLinks = spielLinks
        self._spielRechts = spielRechts
        self._codierer = codierer

    @property
    def spielLinks(self):
        return self._spielLinks

    @property
    def spielRechts(self):
        return self._spielRechts

    @property
    def codierer(self):
        return self._codierer