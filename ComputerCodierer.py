import time
from abc import ABC, abstractmethod
from Spiellogik.RueckmeldungCode import RueckmeldungCode
from Spiellogik.Farbcode import Farbcode


class Codierer(ABC):

    def __init__(self):
        self.geheim_code: Farbcode = Farbcode(None, None, None, None)
        self.bewertung: RueckmeldungCode = RueckmeldungCode(0,0)
        self._is_remote = False

    @abstractmethod
    def lege_geheim_code_fest(self) -> Farbcode:
        pass

    @abstractmethod
    def bewerte_rater_versuch(self, gegebene_farbcode:Farbcode) -> RueckmeldungCode:
        pass

    @property
    def farbcode(self):
        return self.geheim_code

    def versuch_delay(self, sekunden:float=0):
        time.sleep(sekunden)

    @property
    def is_remote(self) -> bool:
        return self._is_remote

    def algorithmus_waehlen(self) -> bool:
        """zeigt ob algorithmus verwendet wird"""
        return False #standard->kein algo








