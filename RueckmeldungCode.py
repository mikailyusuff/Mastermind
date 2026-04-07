from abc import ABC, abstractmethod

from Spiellogik.RueckmeldungCode import RueckmeldungCode
from Spiellogik.Farbcode import Farbcode


class Rater(ABC):
    @abstractmethod
    def code_herausfinden(self, rueckmeldung: RueckmeldungCode) -> Farbcode:
        pass


    def bekommt_vier_stellige_farbcode(self):
        pass