import random
from collections import Counter
from utils.colors import COLORS

class SecretCode:
    def __init__(self, nb_pions: int = 4, ):
        self.nb_pions = nb_pions
        self.couleurs: tuple[str, str, str, str, str, str] = (COLORS["Rouge"], COLORS["Vert"], COLORS["Bleu"], COLORS["Jaune"], COLORS["Magenta"], COLORS["Orange"])
        self.code : list[str] = []
        self.generer_code()

    def generer_code(self) -> None:
        """génération du code secret"""
        self.code = random.choices(list(self.couleurs), k=self.nb_pions)

    def est_trouve(self, tentative: list[str]) -> bool :
            """Renvoie True si la tentative est égale au code secret sinon False"""
            return tentative == self.code 
    
    def comparer(self, tentative: list[str]) -> tuple[int, int]:
        """Renvoie un tuple de pions bien placés et mal placé?"""
        if len(tentative) != len(self.code): 
            raise ValueError(f"La tentative doit avoir {self.nb_pions} couleurs")
        if self.est_trouve(tentative):
            bien_places = self.nb_pions
            mal_places = 0
            return bien_places , mal_places
        else:
            bien_places = sum(p == t for p, t in zip(tentative, self.code))
            mal_places = sum((Counter(tentative) & Counter(self.code)).values())
            return bien_places, mal_places - bien_places