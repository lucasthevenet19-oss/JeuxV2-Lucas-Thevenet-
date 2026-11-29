from player import Player
from vague import Vague


class Game:

    def __init__(self, player: Player, vague: Vague, mongo_client=None):

        self.player = player
        self.vague = vague
        self.mongo_client = mongo_client

    def game_save(self):
        if self.mongo_client is None:
            raise RuntimeError("Aucune connexion MongoDB n'a été fournie.")

        saves = self.mongo_client["game_db"]["saves"]
        save_data = {
            "player_name": self.player.name,
            "player_hp": self.player.hp,
            "player_max_hp": self.player.maxHp,
            "player_attack": self.player.attack_power,
            "player_defense": self.player.defense,
            "vague_actuel": self.vague.vague_actuel,
        }

        saves.update_one(
            {"player_name": self.player.name},
            {"$set": save_data},
            upsert=True,
        )
        print("Sauvegarde effectuée.")

    def game_load(self):
        if self.mongo_client is None:
            raise RuntimeError("Aucune connexion MongoDB n'a été fournie.")

        saves = self.mongo_client["game_db"]["saves"]
        save_data = saves.find_one({"player_name": self.player.name})

        if save_data is None:
            print("Aucune sauvegarde trouvée.")
            return False

        fields = (
            "player_hp",
            "player_max_hp",
            "player_attack",
            "player_defense",
            "vague_actuel",
        )
        missing_fields = [field for field in fields if field not in save_data]

        if missing_fields:
            raise ValueError(
                f"Sauvegarde incomplète : {', '.join(missing_fields)}"
            )

        self.player.hp = save_data["player_hp"]
        self.player.maxHp = save_data["player_max_hp"]
        self.player.attack_power = save_data["player_attack"]
        self.player.defense = save_data["player_defense"]
        self.vague.vague_actuel = save_data["vague_actuel"]

        print("Sauvegarde chargée.")
        return True

    def game_restart(self):
        print("Redémarrage de la game...")
        if self.game_load():
            self.game_launch()

    
    def game_launch(self):
        print("Lancement de la game...")

        if not self.player.is_alive():
            print("Le joueur est KO, impossible de lancer la vague.")
            return

        if not self.vague.monsters:
            print("Attention : La vague est vide ou non initialisée !")
            return

        self.vague.play_vague(self.player)

    def game_end(self):
        print("Fin de la game...")
        self.game_save()


