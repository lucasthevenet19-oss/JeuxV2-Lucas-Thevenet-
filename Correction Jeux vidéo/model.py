"""Couche d'accès aux données MongoDB (DTO + requêtes).

Les classes de ce fichier représentent les documents stockés en base.
Les classes de jeu (game_classes.py) sont construites à partir de ces DTO.
"""
import json
import re
from dataclasses import dataclass
from typing import Dict, List, Any, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from game_classes import Enemy, Equipable, Consumable


@dataclass
class CharacterDB:
    name: str
    hp: int
    defense: int
    attack: int
    
    def __dict__(self):
        return {
            "name": self.name,
            "hp": self.hp,
            "defense": self.defense,
            "attack": self.attack
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "CharacterDB":
        return cls(
            name=data["name"],
            hp=data["hp"],
            defense=data["defense"],
            attack=data["attack"]
        )
        

    @classmethod
    def find_by_name(cls, db, name: str) -> Optional["CharacterDB"]:
        row = db.execute(
            """
            SELECT name, hp, defense, attaque AS attack
            FROM game_character
            WHERE name = ?
            """,
            (name,)
        ).fetchone()
        return cls.from_dict(row) if row else None

    @classmethod
    def find_all(cls, db):
        rows = db.execute(
            """
            SELECT name, hp, defense, attaque AS attack
            FROM game_character
            ORDER BY name
            """
        )
        return [cls.from_dict(row) for row in rows]


@dataclass
class MonsterDB:
    name: str
    hp: int
    defense: int
    attack: int
    dropable: List["Item"]

    def __dict__(self):
        return {
            "name": self.name,
            "hp": self.hp,
            "defense": self.defense,
            "attack": self.attack,
            "dropable": [item.name for item in self.dropable]
        }

    @classmethod
    def from_dict(cls, db, data: Dict[str, Any]) -> "MonsterDB":
        drop_item = data["drop_item"]
        return cls(
            name=data["name"],
            hp=data["hp"],
            defense=data["defense"],
            attack=data["attack"],
            dropable=[Item.get_from_name(db, drop_item)] if drop_item else []
        )

    @classmethod
    def find_all(cls, db) -> List["MonsterDB"]:
        rows = db.execute(
            """
            SELECT name, hp, defense, attaque AS attack, drop_item
            FROM monster
            ORDER BY name
            """
        )
        return [cls.from_dict(db, row) for row in rows]

    @classmethod
    def find_by_name(cls, db, name: str) -> Optional["MonsterDB"]:
        row = db.execute(
            """
            SELECT name, hp, defense, attaque AS attack, drop_item
            FROM monster
            WHERE name = ?
            """,
            (name,)
        ).fetchone()
        return cls.from_dict(db, row) if row else None

    def to_enemy(self, db, difficulty: "Difficulty") -> "Enemy":
        """Construit un ennemi de jeu avec les multiplicateurs du lap appliqués."""
        from game_classes import Enemy

        hp = int(self.hp * difficulty.health_multiplier)
        return Enemy(
            name=self.name,
            hp=hp,
            max_hp=hp,
            attack=int(self.attack * difficulty.attack_multiplier),
            defense=int(self.defense * difficulty.defense_multiplier),
            dropables=[item.to_game_item(db, difficulty.item_multiplier)
                       for item in self.dropable]
        )


@dataclass
class ScoreDB:
    player_name: str
    score: int

    def __dict__(self):
        return {
            "player_name": self.player_name,
            "score": self.score
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ScoreDB":
        return cls(player_name=data["player_name"], score=data["score"])

    @classmethod
    def get_leaderboard(cls, db, limit: int = 10) -> List["ScoreDB"]:
        rows = db.execute(
            """
            SELECT player_name, high_score AS score
            FROM player_score
            ORDER BY high_score DESC
            LIMIT ?
            """,
            (limit,)
        )
        return [cls.from_dict(row) for row in rows]

    def save(self, db) -> None:
        db.execute(
            """
            INSERT INTO "save" ("player_name", "score")
            VALUES (?, ?)
            ON CONFLICT("player_name") DO UPDATE SET "score" = excluded."score"
            """,
            (self.player_name, self.score)
        )
        db.execute(
            """
            INSERT INTO "player_score"
                ("player_name", "score", "high_score", "date_partie", "total_games")
            VALUES (?, ?, ?, DATE("now"), 1)
            ON CONFLICT("player_name") DO UPDATE SET
                "score" = excluded."score",
                "high_score" = MAX("player_score"."high_score", excluded."high_score"),
                "date_partie" = DATE("now"),
                "total_games" = "player_score"."total_games" + 1
            """,
            (self.player_name, self.score, self.score)
        )
        db.commit()


@dataclass
class CharacterSaveDB:
    name: str
    hp: int
    equipement: List["Item"]

    def __dict__(self):
        return {
            "name": self.name,
            "hp": self.hp,
            "equipement": [item.name for item in self.equipement]
        }

    @classmethod
    def from_dict(cls, db, data: Dict[str, Any]) -> "CharacterSaveDB":
        return cls(
            name=data["name"],
            hp=data["hp"],
            equipement=[Item.get_from_name(db, item_name)
                        for item_name in data.get("equipement", [])]
        )


@dataclass
class MonsterSaveDB:
    name: str
    hp: int

    def __dict__(self):
        return {
            "name": self.name,
            "hp": self.hp
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "MonsterSaveDB":
        return cls(name=data["name"], hp=data["hp"])


@dataclass
class SaveDB:
    player_name: str
    score: int
    equipe: List[CharacterSaveDB]
    monsters: List[MonsterSaveDB]
    inventaire: List["Item"]
    vague_actuelle: int = 1

    def __dict__(self):
        return {
            "player_name": self.player_name,
            "score": self.score,
            "vague_actuelle": self.vague_actuelle,
            "equipe": [char.__dict__() for char in self.equipe],
            "monsters": [mon.__dict__() for mon in self.monsters],
            "inventaire": [item.name for item in self.inventaire]
        }

    @classmethod
    def from_dict(cls, db, data: Dict[str, Any]) -> "SaveDB":
        return cls(
            player_name=data["player_name"],
            score=data.get("score", 0),
            vague_actuelle=data.get("vague_actuelle", 1),
            equipe=[CharacterSaveDB.from_dict(db, char)
                    for char in data.get("equipe", [])],
            monsters=[MonsterSaveDB.from_dict(db, mon)
                      for mon in data.get("monsters", [])],
            inventaire=[Item.get_from_name(db, item_name)
                        for item_name in data.get("inventaire", [])]
        )

    @classmethod
    def find_all(cls, db) -> List["SaveDB"]:
        rows = db.execute(
            "SELECT payload FROM game_save_data ORDER BY player_name"
        )
        return [
            cls.from_dict(db, json.loads(row["payload"]))
            for row in rows
        ]

    @classmethod
    def find_by_player(cls, db, player_name: str) -> Optional["SaveDB"]:
        row = db.execute(
            "SELECT payload FROM game_save_data WHERE player_name = ?",
            (player_name,)
        ).fetchone()
        if row is None:
            return None
        return cls.from_dict(db, json.loads(row["payload"]))

    def save(self, db) -> None:
        db.execute(
            """
            INSERT INTO "save" ("player_name", "score")
            VALUES (?, ?)
            ON CONFLICT("player_name") DO UPDATE SET "score" = excluded."score"
            """,
            (self.player_name, self.score)
        )
        db.execute(
            """
            INSERT INTO vague_save (player_name) VALUES (?)
            ON CONFLICT(player_name) DO NOTHING
            """,
            (self.player_name,)
        )
        db.execute(
            """
            INSERT INTO game_save_data (player_name, payload)
            VALUES (?, ?)
            ON CONFLICT(player_name) DO UPDATE SET payload = excluded.payload
            """,
            (
                self.player_name,
                json.dumps(self.__dict__(), ensure_ascii=False)
            )
        )
        db.commit()

    @classmethod
    def delete(cls, db, player_name: str) -> None:
        db.execute(
            "DELETE FROM game_save_data WHERE player_name = ?",
            (player_name,)
        )
        db.execute(
            "DELETE FROM vague_save WHERE player_name = ?",
            (player_name,)
        )
        db.commit()


@dataclass
class Item:
    name: str
    item_type: str
    rarity: str
    effect: Dict[str, int]
    consumable: bool

    def __dict__(self):
        return {
            "name": self.name,
            "item_type": self.item_type,
            "rarity": self.rarity,
            "effect": self.effect,
            "consumable": self.consumable
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Item":
        return cls(
            name=data["name"],
            item_type=data["item_type"],
            rarity=data["rarity"],
            effect=data["effect"],
            consumable=data["consumable"]
        )

    @classmethod
    def get_drop_rate(cls, db, rarity: str) -> float:
        row = db.execute(
            'SELECT drop_rate FROM rarete WHERE name = ?',
            (rarity,)
        ).fetchone()
        if row is None:
            raise ValueError(f"Rareté inconnue : {rarity}")
        return float(row["drop_rate"]) / 100

    @classmethod
    def get_from_name(cls, db, name: str) -> "Item":
        row = db.execute(
            """
            SELECT name, item_type, rarete AS rarity, effect
            FROM item
            WHERE name = ?
            """,
            (name,)
        ).fetchone()
        if row is None:
            raise ValueError(f"Item inconnu : {name}")

        description = row["effect"].casefold()
        amount_match = re.search(r"\d+", description)
        if amount_match is None:
            raise ValueError(f"Effet SQL non reconnu pour l'objet : {name}")

        amount = int(amount_match.group())
        effect = {}
        if "vie" in description:
            effect["hp"] = amount
        if "attaque" in description:
            effect["attack"] = amount
        if "défense" in description:
            effect["defense"] = amount
        if not effect:
            raise ValueError(f"Effet SQL non reconnu pour l'objet : {name}")

        return cls(
            name=row["name"],
            item_type=row["item_type"],
            rarity=row["rarity"],
            effect=effect,
            consumable=row["item_type"].casefold() == "consommable"
        )

    def to_game_item(self, db, item_multiplier: float = 1.0) -> "Equipable | Consumable":
        from game_classes import Consumable, Equipable

        item_class = Consumable if self.consumable else Equipable
        drop_rate = min(1.0, Item.get_drop_rate(
            db, self.rarity) * item_multiplier)
        return item_class(
            name=self.name,
            item_type=self.item_type,
            stats=dict(self.effect),
            drop_rate=drop_rate,
            rarity=self.rarity
        )


@dataclass
class VagueDB:
    start_number: int
    end_number: int
    monsters: List[MonsterDB]

    def __dict__(self):
        return {
            "start_number": self.start_number,
            "end_number": self.end_number,
            "monsters": [mon.__dict__() for mon in self.monsters]
        }

    @classmethod
    def find_wave_number(cls, db, vague_actuelle: int) -> int:
        """Ramène le numéro de vague dans [1, max_wave] (les vagues bouclent à chaque lap)."""
        max_wave = cls._get_max_wave(db)
        return (vague_actuelle - 1) % max_wave + 1

    @classmethod
    def get_lap(cls, db, vague_actuelle: int) -> int:
        return (vague_actuelle - 1) // cls._get_max_wave(db) + 1

    @classmethod
    def get_wave(cls, db, vague_bornee: int):
        row = db.execute(
            """
            SELECT id, start_number, end_number, monster
            FROM vague
            WHERE start_number <= ? AND end_number >= ?
            """,
            (vague_bornee, vague_bornee)
        ).fetchone()
        if row is None:
            raise ValueError(f"Aucune vague trouvée pour le numéro {vague_bornee}")
        return row

    @classmethod
    def get_enemies(cls, db, vague_bornee: int, lap: int) -> List["Enemy"]:
        wave = cls.get_wave(db, vague_bornee)
        difficulty = Difficulty.get_difficulty(db, lap)
        monster = MonsterDB.find_by_name(db, wave["monster"])
        if monster is None:
            raise ValueError(f"Monstre inconnu pour la vague {vague_bornee}")
        return [monster.to_enemy(db, difficulty)]

    @classmethod
    def _get_max_wave(cls, db) -> int:
        row = db.execute(
            "SELECT MAX(end_number) AS max_wave FROM vague"
        ).fetchone()
        if row is None or row["max_wave"] is None:
            raise ValueError("Impossible de déterminer le nombre maximum de vagues")
        return row["max_wave"]

    @classmethod
    def _get_max_wave(cls, db) -> int:
        row = db.execute(
            "SELECT MAX(end_number) AS max_wave FROM vague"
        ).fetchone()
        if row is None or row["max_wave"] is None:
            raise ValueError("Impossible de déterminer le nombre maximum de vagues")
        return row["max_wave"]


@dataclass
class Difficulty:
    lap: int
    health_multiplier: float
    attack_multiplier: float
    defense_multiplier: float
    item_multiplier: float

    def __dict__(self):
        return {
            "lap": self.lap,
            "health_multiplier": self.health_multiplier,
            "attack_multiplier": self.attack_multiplier,
            "defense_multiplier": self.defense_multiplier,
            "item_multiplier": self.item_multiplier
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Difficulty":
        return cls(
            lap=data["lap"],
            health_multiplier=data["health_multiplier"],
            attack_multiplier=data["attack_multiplier"],
            defense_multiplier=data["defense_multiplier"],
            item_multiplier=data["item_multiplier"]
        )

    @classmethod
    def get_difficulty(cls, db, lap: int) -> "Difficulty":
        row = db.execute(
            "SELECT * FROM difficulte WHERE lap = ?",
            (lap,)
        ).fetchone()

        if row is None:
            row = db.execute(
                "SELECT * FROM difficulte ORDER BY lap DESC LIMIT 1"
            ).fetchone()

        if row is None:
            raise ValueError(
                f"Impossible de trouver la difficulté pour le LAP {lap}"
            )
        return cls.from_dict(row)
    
@dataclass
class Rarity:
    name: str
    drop_rate: float

    def __dict__(self):
        return {
            "name": self.name,
            "drop_rate": self.drop_rate
        }
