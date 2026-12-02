import random
from collections import Counter


class SecretCode:
    def __init__(self, couleurs: dict[str, str], nb_pions: int = 4, ):
        self.nb_pions = nb_pions
        self.couleurs = couleurs
        self.code : list[str] = []
        self.generer_code()

    def generer_code(self) -> None:
        """génération du code secret"""
        self.code = random.choices(list(self.couleurs), k=self.nb_pions)

    def comparer(self, tentative: list[str]) -> tuple[int, int]:
        """Renvoie un tuple de pions bien placés et mal placé?"""
        if len(tentative) != len(self.code): 
            raise ValueError(f"La tentative doit avoir {self.nb_pions} couleurs")
        
        bien_places = sum(p == t for p, t in zip(tentative, self.code))
        mal_places = sum((Counter(tentative) & Counter(self.code)).values())
        
        return bien_places, mal_places - bien_places

    def est_trouve(self, tentative: list[str]) -> bool :
        return tentative == self.code 