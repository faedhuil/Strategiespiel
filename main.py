'''
Algorithmus:

Wenn eigene Figur nicht aktiv:
        Abbruch

    Wenn Ziel nicht aktiv:
        Abbruch

    Berechne Schaden oder Effekt

    Wenn Spezialfähigkeit verfügbar:
        spezialfaehigkeit(ziel)
    Sonst:
        angriff(ziel)

    Prüfe:
        Falls Ziel HP <= 0:
            Ziel ist besiegt

'''

from abc import ABC, abstractmethod
import random

class Spezialfaehigkeit(ABC):

    @abstractmethod
    def ausfuehren(self, anwender, ziel):
        pass

# Klasse Spielfigur

class Spielfigur(ABC):
    
    def __init__(self, name: str, hp: int):
        self._name = name
        self._max_hp = hp
        self.__hp = hp

    @property
    def hp(self):
        return self.__hp
    
    @hp.setter
    def hp(self, wert):
        if wert < 0:
            self.__hp = 0
        elif wert > self._max_hp:
            self.__hp = self._max_hp
        else:
            self.__hp = wert
    
    def ist_aktiv(self):
        return self.__hp > 0
    
    def nehme_schaden(self, schaden: int):
        self.hp = self.__hp - schaden

    def heile(self, punkte: int):
        self.hp = self.__hp + punkte

    def angriff(self, ziel, waffe=None):
        if not self.ist_aktiv():
            return
        
        basis_schaden = random.randint(5, 15)

        if waffe:
            print(f"{self._name} greift mit {waffe} an!")
            basis_schaden += 5
        else:
            print(f"{self._name} greift an!")

        ziel.nehme_schaden(basis_schaden)

    def fuehre_zug_aus(self, ziel):
        if not self.ist_aktiv():
            print(f"{self._name} ist besiegt und kann nicht handeln.")
            return
        
        if not ziel.ist_aktiv():
            print(f"{ziel._name} ist bereits besiegt.")
            return
        if random.random() < 0.3:
            self.spezialfaehigkeit(ziel)
        else:
            self.angriff(ziel)

    @abstractmethod
    def spezialfaehigkeit(self, ziel):
        pass

    def __str__(self):
        return(f"{self._name} (HP: {self.__hp}/{self._max_hp})")
    
# Klasse Krieger

class Krieger(Spielfigur):
    def spezialfaehigkeit(self, ziel):
        print(f"{self._name} greift mit dem Schwert an")
        ziel.nehme_schaden(20)

# Klasse Magier

class Magier(Spielfigur):
    def spezialfaehigkeit(self, ziel):
        print(f"{self._name} erschafft einen Feuerball!")
        ziel.nehme_schaden(25)

# Klasse Heiler

class Heiler(Spielfigur):
    def spezialfaehigkeit(self, ziel):
        print(f"{self._name} heilt sich selbst!")
        self.heile(20)


class KampfManager:
    
    def __init__(self, figuren: list[Spielfigur]):
        self._figuren = figuren

    def kampfrunde(self):
        print("=== Neue Runde ===")

        for figur in self._figuren:
            gegner = random.choice(self._figuren)

            if gegner != figur:
                figur.fuehre_zug_aus(gegner)

        print("\nStatus: ")
        for figur in self._figuren:
            print(figur)


# Beispiel

if __name__ == "__main__":

    team = [
        Krieger("Arthos", 100),
        Magier("Merlin", 80),
        Heiler("Luna", 70)
    ]

    manager = KampfManager(team)

    for _ in range(3):
        manager.kampfrunde()
        print()




