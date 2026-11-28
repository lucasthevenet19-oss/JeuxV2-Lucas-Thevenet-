from player import Player
from vague import Vague


class Game:

    def __init__(self, player: Player, vague: Vague, mongo_client=None):
        
        self.player = player
        self.vague = vague
        self.mongo_client = mongo_client

    def game_save(self):
        print("Sauvegarde de la game...")

    def game_load(self):
        print("Chargement de la game...")

    def game_launch(self):
        print("Lancement de la game...")

        if self.vague and self.vague.monsters:
            self.vague.play_vague()
            print(f"Player {self.player.name} is ready to fight!")
        else:
            print("Attention : La vague est vide ou non initialisée !")

    def game_end(self):
        print("Fin de la game...")
        self.game_save()

    def game_restart(self):
        print("Redémarrage de la game...")
        self.game_load()
        self.game_launch()

