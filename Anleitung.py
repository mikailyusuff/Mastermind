from abc import ABC, abstractmethod
from collections import Counter
from Spiellogik.Farbcode import Farbcode
from Spiellogik.RueckmeldungCode import RueckmeldungCode
from Spiellogik.Farbe import Farbe
import random
from collections import defaultdict


class Algorithmus(ABC):

    def __init__(self):
        super().__init__()
        self.answer_list = []
        self.score_dictionary = {}
        self.alter_rateversuch = ()
        self.moegliche_geheimcodes = []
        self.schon_geratene_codes = []


    @abstractmethod
    def raten(self, rueckmeldung: RueckmeldungCode, steck_plaetze, farbe_anzahl):
        pass



class KnuthAlgorithmus(Algorithmus):
    def __init__(self):
        super().__init__()
        self.steck_plaetze = None
        self.farben = None

    def initialisiere(self, steck_plaetze, farben):
        print(f"=== DEBUG: KnuthAlgorithmus.initialisiere({steck_plaetze}, {farben}) aufgerufen ===")
        self.steck_plaetze = steck_plaetze
        self.farben = farben
        self.answer_list = []
        self.score_dictionary = {}
        self.alter_rateversuch = None
        self.moegliche_geheimcodes = []
        self.schon_geratene_codes = []

    def raten(self, rueckmeldung: RueckmeldungCode, steck_plaetze, farbe_anzahl) -> Farbcode:
        if steck_plaetze == 4 and farbe_anzahl == 6:
            super_superhirn = False
        if steck_plaetze == 5 and farbe_anzahl == 8:
            super_superhirn = True
        
        
        #erster zug
        if not self.answer_list and rueckmeldung == None: 
            self.answer_list = self.erstelle_answer_list(super_superhirn) #Liste mit allen möglichen Farbkombinationen erstellen
        
        #wenn score dictionary noch nicht erstellt 
        if not self.score_dictionary:
            self.score_dictionary = self.erstelle_score_dictionary() #erstellen vom score dictionary
            
        #wenn erster Zug dann ist der erste Rateversuch 1, 1, 2, 2 bzw. 1,1,2,2,3 für supersuperhirn
        if self.alter_rateversuch is None:
            if not super_superhirn:
                neuer_ratecode = (1, 1, 2, 2)
            if super_superhirn:
                neuer_ratecode = (1, 1, 2, 2, 3)
            self.moegliche_geheimcodes = self.answer_list.copy()
            
        else:
            #Anzahl der schwarzen und weissen pins aus dem Rückmeldung code holen
            schwarz_anz = 0
            weiss_anz = 0
            for pin in rueckmeldung:
                if pin == Farbe.SCHWARZ:
                    schwarz_anz += 1
                if pin == Farbe.WEISS:
                    weiss_anz += 1

            rueckmeldung_tupel = (schwarz_anz, weiss_anz) #Tupel mit der Rückmeldung erstellen
            if not self.moegliche_geheimcodes:
                self.moegliche_geheimcodes = self.answer_list.copy() #wenn es noch keine Liste von möglichen Codes 
                                                                    #gibt wird erstmal die ganze answer_list benutzt
            
            neue_moegliche_geheimcodes = []
            #for geheimcode, feedback in self.score_dictionary[self.alter_rateversuch].items():
            for geheimcode in self.moegliche_geheimcodes:
                feedback = self.erstelle_feedback(self.alter_rateversuch, geheimcode)
                if feedback == rueckmeldung_tupel: #es werden nur geheimcodes in neue mögliche Geheimcodes aufgenommen die mit dem letzten Feedback übereinstimmen
                    if geheimcode not in self.schon_geratene_codes: #nur geheimcode reintun die nicht schonmal geraten wurden
                        neue_moegliche_geheimcodes.append(geheimcode)

            self.moegliche_geheimcodes = neue_moegliche_geheimcodes
            
            #wenn nur noch ein code in moegliche_geheimcodes dann wird der gewählt
            if len(self.moegliche_geheimcodes) == 1:
                neuer_ratecode = self.moegliche_geheimcodes[0]
            else:
                if super_superhirn:
                    #nur 200 codes nehmen für performance 
                    test_gruppe = []
                    test_gruppe.extend(self.moegliche_geheimcodes[:100]) #ersten 100 Codes einfügen in testgruppe

                    ungeratene_codes = [code for code in self.answer_list if code not in self.schon_geratene_codes]
                    test_gruppe.extend(ungeratene_codes[:100]) #ersten 200 codes zu testgruppe hinzufügen

                    test_gruppe = list(set(test_gruppe)) #Duplikate rausschmeissen
                else: #wenn superhirn
                    ungeratene_codes = [code for code in self.answer_list if code not in self.schon_geratene_codes]
                    test_gruppe = self.answer_list #ganze answer_list nehmen weil es keine performance Probleme gibt

                all_worst_cases = {}
                for testversuch in test_gruppe: #geändert: war ungeratene_codes davor!!
                    anz_feedbacks = {}
                    for geheimcode in self.moegliche_geheimcodes:
                        feedback = self.erstelle_feedback(testversuch, geheimcode)           
                        if feedback not in anz_feedbacks:
                            anz_feedbacks[feedback] = 1
                        else:
                            anz_feedbacks[feedback] += 1
                    if anz_feedbacks:
                        worst_case_anz = max(anz_feedbacks.values())
                    else:
                        worst_case_anz = 0


                    all_worst_cases[testversuch] = worst_case_anz


                niedrigster_worstcase = float('inf')
                for rateversuch, worst_case in all_worst_cases.items():
                    if worst_case < niedrigster_worstcase:
                        niedrigster_worstcase = worst_case
                        neuer_ratecode = rateversuch

        
        self.schon_geratene_codes.append(neuer_ratecode)
        neuer_farbcode = [Farbe(f) for f in neuer_ratecode] #ratecode in Farbcode Objekt umwandeln
        self.alter_rateversuch = neuer_ratecode
        return Farbcode(*neuer_farbcode) #* entpackt die Liste

    def cartesian_product(self, *farben, positions=4):
        #farben sind die die Farben die zur Verfügung stehen (6 für Superhirn, 8 für SuperSuperhirn)
        #positions ist die Anzahl der Positionen (4 für Superhirn, 5 für SuperSuperhirn)
        if positions < 0:
            raise ValueError("Positionen müssen größer als 0 sein")
        farben_als_tuple = tuple(farben) #wandelt die Liste mit dem Faben in tupel um

        result = [[]] #leere Liste erstellen
        for _ in range(positions):
            result = [x+[y] for x in result for y in farben_als_tuple]

        for product in result:
            yield tuple(product)
    

    #Liste mit allen möglichen Farbkombinationen erstellen
    def erstelle_answer_list(self, super_superhirn: bool): 

        if not super_superhirn: #wenn normaler Superhirn Spiel dann 6 Farben und 4 Positionen
            answer_list = self.cartesian_product(*[1, 2, 3, 4, 5, 6], positions=4)
        if super_superhirn:
            answer_list = self.cartesian_product(*[1, 2, 3, 4, 5, 6, 7, 8], positions=5)

        return list(answer_list)
    

    def erstelle_score_dictionary(self):
        return {}
        #score dictionary mit [Rateversuch][Geheimcode] -> Rückmeldung, also ein dict mit innerem dict
        '''for rateversuch in self.answer_list:
            inner_dict = {} #inneres dict erstellen
            for geheimcode in self.answer_list:
                anz_schwarz, anz_weiss = self.berechne_rueckmeldung(rateversuch, geheimcode) #für jeden geheimcode die rückmeldung berechnen
                inner_dict[geheimcode] = (anz_schwarz, anz_weiss) #Rückmeldung in innerem dict speichern
            self.score_dictionary[rateversuch] = inner_dict #inneres dict für jeden rateversuch speichern 

            #debug
        print("score_dict erstellt")
        return self.score_dictionary'''
         
    
    #nur feedback erstellen wenn benötigt
    def erstelle_feedback(self, ratecode, geheimcode):
        if ratecode not in self.score_dictionary:
            self.score_dictionary[ratecode] = {} #leeres dict erstellen fallsnoch kein Eintrag für diesen ratecode
        if geheimcode not in self.score_dictionary[ratecode]:
            feedback = self.berechne_rueckmeldung(ratecode, geheimcode)
            self.score_dictionary[ratecode][geheimcode] = feedback
        return self.score_dictionary[ratecode][geheimcode]


    def berechne_rueckmeldung(self, rateversuch, geheimcode):
        
        anz_schwarz = 0
        rateversuch_list = list(rateversuch) #rateversuch Tupel in Liste umwandeln
        geheimcode_list = list(geheimcode)
        copy_rateversuchlist = rateversuch_list.copy()
        copy_geheimcodelist = geheimcode_list.copy()
        i = 0
        while i < len(copy_rateversuchlist):
            if copy_rateversuchlist[i] == copy_geheimcodelist[i]:
                anz_schwarz += 1
                copy_rateversuchlist.pop(i) #Element an index i aus Liste entfernen
                copy_geheimcodelist.pop(i)
            else:
                i += 1
            
        anz_weiss = 0
        #zählen wie oft jede Farbe im Rateversuch vorkommt
        for farbe in set(copy_rateversuchlist):
            anzahl_rateversuch = copy_rateversuchlist.count(farbe)
            anzahl_geheimcode = copy_geheimcodelist.count(farbe)
            anz_weiss += min(anzahl_rateversuch, anzahl_geheimcode)
    
        return anz_schwarz, anz_weiss


class SimplerAlgorithmus(Algorithmus):
    
    def __init__(self):
        super().__init__()
        self.code_heaufigkeiten = defaultdict(int) #wie oft jeder code schon vorgekommen ist in der liste der möglichen codes
        self.steck_plaetze = None
        self.farben = None

    def initialisiere(self, steck_plaetze, farben):
        self.steck_plaetze = steck_plaetze
        self.farben = farben

    def raten(self, rueckmeldung: RueckmeldungCode, steck_plaetze, farbe_anzahl) -> Farbcode:
        if steck_plaetze == 4 and farbe_anzahl == 6:
            super_superhirn = False
        if steck_plaetze == 5 and farbe_anzahl == 8:
            super_superhirn = True

        #erster zug
        if not self.answer_list and rueckmeldung == None: 
            self.answer_list = self.erstelle_answer_list(super_superhirn) #Liste mit allen möglichen Farbkombinationen erstellen
    
        #wenn score dictionary noch nicht erstellt
        if not self.score_dictionary:
            self.score_dictionary = self.erstelle_score_dictionary() #erstellen vom score dictionary
            
        #wenn es noch keinen Rateversuch davor gab
        if not self.alter_rateversuch:
            if not super_superhirn:
                neuer_ratecode = tuple(random.randint(1, 6) for _ in range(4)) #random zahlen zwischen 1 und 6 für den ersten Rateversuch
            if super_superhirn:
                neuer_ratecode = tuple(random.randint(1, 8) for _ in range(5)) #random zahlen zwischen 1 und 8 für den ersten Rateversuch (supersuperhirn)
            self.moegliche_geheimcodes = self.answer_list.copy() #wenn erster zug dann sind mögliche codes alle
            #self.alter_rateversuch = neuer_ratecode 

        #wenn es schon einen rateversuch davor gab
        else: 
            #Anzahl der schwarzen und weissen pins aus dem Rückmeldung code holen
            schwarz_anz = 0
            weiss_anz = 0
            for pin in rueckmeldung: #Anzahl der schwarzen und weissen stecker zählen
                if pin == Farbe.SCHWARZ:
                    schwarz_anz += 1
                if pin == Farbe.WEISS:
                    weiss_anz += 1
            rueckmeldung_tupel = (schwarz_anz, weiss_anz) #Tupel mit der Rückmeldung erstellen

            neue_moegliche_geheimcodes = []
            
            for geheimcode in self.moegliche_geheimcodes:
                feedback = self.erstelle_feedback(self.alter_rateversuch, geheimcode)
            #for geheimcode, feedback in self.score_dictionary[self.alter_rateversuch].items():
                if feedback == rueckmeldung_tupel: #es werden nur geheimcodes in neue mögliche Geheimcodes aufgenommen die mit dem letzten Feedback übereinstimmen
                    if geheimcode not in self.schon_geratene_codes: #nur geheimcode reintun die nicht schonmal geraten wurden
                        neue_moegliche_geheimcodes.append(geheimcode)
                
            feedback_verteilung = {}
            for geheimcode, feedback in self.score_dictionary[self.alter_rateversuch].items():
                if feedback not in feedback_verteilung:
                    feedback_verteilung[feedback] = 0
                feedback_verteilung[feedback] += 1

            #damit nicht so schnell code erraten wird
            if not super_superhirn:
                rand = random.randint(1, 5)
                if rand == 1 or rand == 2 or rand == 3: #wahrscheinlichkeit dass neue mögliche geheimcodes gesetzt werden ist 50%
                    self.moegliche_geheimcodes = neue_moegliche_geheimcodes
            else:
                rand = random.randint(1, 4)
                if rand == 1 or rand == 2 or rand == 3: #wahrscheinlichkeit dass neue mögliche geheimcodes gesetzt werden ist 50%
                    self.moegliche_geheimcodes = neue_moegliche_geheimcodes

            #für alle möglichen geheimcodes ihr vorkommen in dem dict von code häufigkeiten um eins erhöhen
            for code in self.moegliche_geheimcodes:
                self.code_heaufigkeiten[code] += 1

            # wenn nur noch ein farbcode in der Liste der möglichen codes dann ist das die Lösung
            if len(self.moegliche_geheimcodes) == 1:
                neuer_ratecode = self.moegliche_geheimcodes[0]

            else: 
    
                #neuer_ratecode = random.choice(self.moegliche_geheimcodes)
                # es wird eine zufällige Zahl zwischen 1 und 8 ausgewählt
                rand_num = random.randint(1, 100) #wenn die Zahl 1 ist, dann wird der schnellere 
                #Algorithmus zum auswählen des neuen codes benutzt
                if rand_num == 1:
                    #hier wird der häufigste code aus den möglichen codes ausgewählt
                    heaufigster_code = None
                    meiste_heaufigkeit = -1
                    for code in self.moegliche_geheimcodes:
                        heaufigkeit = self.code_heaufigkeiten[code]
                    
                        if heaufigkeit > meiste_heaufigkeit:
                            meiste_heaufigkeit = heaufigkeit
                            heaufigster_code = code
                    if heaufigster_code:
                        neuer_ratecode = heaufigster_code
                else:
                    #ansonsten wird ein random farbcode aus den möglichen farbcodes benutzt
                    #neuer_ratecode = random.choice(self.moegliche_geheimcodes)
                    if not super_superhirn:
                        neuer_ratecode = tuple(random.randint(1, 6) for _ in range(4)) #random zahlen zwischen 1 und 6 für den ersten Rateversuch
                    if super_superhirn:
                        neuer_ratecode = tuple(random.randint(1, 8) for _ in range(5))
                    self.moegliche_geheimcodes.append(neuer_ratecode)


        self.schon_geratene_codes.append(neuer_ratecode)
        neuer_farbcode = [Farbe(f) for f in neuer_ratecode] #ratecode in Farbcode Objekt umwandeln
        self.alter_rateversuch = neuer_ratecode 
        return Farbcode(*neuer_farbcode) #* entpackt die Liste
    

    def cartesian_product(self, *farben, positions=4):
        #farben sind die die Farben die zur Verfügung stehen (6 für Superhirn, 8 für SuperSuperhirn)
        #positions ist die Anzahl der Positionen (4 für Superhirn, 5 für SuperSuperhirn)
        if positions < 0:
            raise ValueError("Positionen müssen größer als 0 sein")
        farben_als_tuple = tuple(farben) #wandelt die Liste mit dem Faben in tupel um

        result = [[]] #leere Liste erstellen
        for _ in range(positions):
            result = [x+[y] for x in result for y in farben_als_tuple]

        for product in result:
            yield tuple(product)

    #Liste mit allen möglichen Farbkombinationen erstellen
    def erstelle_answer_list(self, super_superhirn: bool): 

        if not super_superhirn: #wenn normaler Superhirn Spiel dann 6 Farben und 4 Positionen
            answer_list = self.cartesian_product(*[1, 2, 3, 4, 5, 6], positions=4)
        if super_superhirn:
            answer_list = self.cartesian_product(*[1, 2, 3, 4, 5, 6, 7, 8], positions=5)

        return list(answer_list)
    
    def erstelle_score_dictionary(self):
        return {}
        '''#score dictionary mit [Rateversuch][Geheimcode] -> Rückmeldung, also ein dict mit innerem dict
        for rateversuch in self.answer_list:
            inner_dict = {} #inneres dict erstellen
            for geheimcode in self.answer_list:
                anz_schwarz, anz_weiss = self.berechne_rueckmeldung(rateversuch, geheimcode) #für jeden geheimcode die rückmeldung berechnen
                inner_dict[geheimcode] = (anz_schwarz, anz_weiss) #Rückmeldung in innerem dict speichern
            self.score_dictionary[rateversuch] = inner_dict #inneres dict für jeden rateversuch speichern 

        return self.score_dictionary'''
    

    #nur feedback erstellen wenn benötigt
    def erstelle_feedback(self, ratecode, geheimcode):
        if ratecode not in self.score_dictionary:
            self.score_dictionary[ratecode] = {} #leeres dict erstellen fallsnoch kein Eintrag für diesen ratecode
        if geheimcode not in self.score_dictionary[ratecode]:
            feedback = self.berechne_rueckmeldung(ratecode, geheimcode)
            self.score_dictionary[ratecode][geheimcode] = feedback
        return self.score_dictionary[ratecode][geheimcode]

    def berechne_rueckmeldung(self, rateversuch, geheimcode):
        
        anz_schwarz = 0
        rateversuch_list = list(rateversuch) #rateversuch Tupel in Liste umwandeln
        geheimcode_list = list(geheimcode)
        copy_rateversuchlist = rateversuch_list.copy()
        copy_geheimcodelist = geheimcode_list.copy()
        i = 0
        while i < len(copy_rateversuchlist):
            if copy_rateversuchlist[i] == copy_geheimcodelist[i]:
                anz_schwarz += 1
                copy_rateversuchlist.pop(i) #Element an index i aus Liste entfernen
                copy_geheimcodelist.pop(i)
            else:
                i += 1
            
        anz_weiss = 0
        #zählen wie oft jede Farbe im Rateversuch vorkommt
        for farbe in set(copy_rateversuchlist):
            anzahl_rateversuch = copy_rateversuchlist.count(farbe)
            anzahl_geheimcode = copy_geheimcodelist.count(farbe)
            anz_weiss += min(anzahl_rateversuch, anzahl_geheimcode)
    
        return anz_schwarz, anz_weiss
    