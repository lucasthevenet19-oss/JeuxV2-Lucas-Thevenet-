from ennemy import Enemy
from player import Player


class Vague:
    def __init__(self, numero: int):
        self.vague_actuel = numero
        self.monsters = []

    def pick_enemies(self, liste: list[Enemy]):
        self.monsters = liste

    def _choose_target(self, living_monsters):
        while True:
            print("\nCible dispo :")
            for i, m in enumerate(living_monsters, 1):
                print(f"[{i}] {m.name} (PV: {m.hp}/{m.maxHp})")

            choix = input("Ton choix -> ").strip()
            
            if choix.isdigit():
                idx = int(choix) - 1
                if 0 <= idx < len(living_monsters):
                    return living_monsters[idx]
            
            print("Erreur, recommence.")

    def play_vague(self, player: Player) -> bool:
        if not self.monsters:
            print("Pas de monstres ici.")
            return False

        print(f"\n--- VAGUE {self.vague_actuel} ---")
        print(f"{len(self.monsters)} monstres débarquent !")

        while player.is_alive():
            vivants = [m for m in self.monsters if m.is_alive()]
            if not vivants:
                break

            print(f"\nPV de {player.name} : {player.hp}/{player.maxHp}")
            cible = self._choose_target(vivants)

            pv_avant = cible.hp
            player.attack_target(cible)
            degats = pv_avant - cible.hp
            print(f"Pan ! {degats} dégâts mis à {cible.name}.")

            # Riposte des monstres
            for m in vivants:
                if m.is_alive():
                    m.attack(player)
                    print(f"Il te reste {player.hp}/{player.maxHp} PV.")
                    if not player.is_alive():
                        break

        if player.is_alive():
            print(f"Bien joué, vague {self.vague_actuel} torchée !")
            return True

        print("T'es mort...")
        return False

    def get_difficulty(self) -> int:
        return sum(m.difficulty for m in self.monsters)