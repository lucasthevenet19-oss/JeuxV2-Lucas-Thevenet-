CREATE TABLE IF NOT EXISTS "rarete" (
	"name" VARCHAR,
	"drop_rate" INTEGER,
	PRIMARY KEY("name")
);

CREATE TABLE IF NOT EXISTS "item" (
	"name" VARCHAR,
	"item_type" VARCHAR,
	"rarete" VARCHAR,
	"effect" VARCHAR,
	PRIMARY KEY("name"),
	FOREIGN KEY ("rarete") REFERENCES "rarete"("name")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "monster" (
	"name" VARCHAR,
	"attaque" INTEGER,
	"defense" INTEGER,
	"hp" INTEGER,
	"drop_item" VARCHAR,
	PRIMARY KEY("name"),
	FOREIGN KEY ("drop_item") REFERENCES "item"("name")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "vague" (
	"id" INTEGER,
	"start_number" INTEGER,
	"end_number" INTEGER NOT NULL,
	"monster" VARCHAR,
	PRIMARY KEY("id"),
	FOREIGN KEY ("monster") REFERENCES "monster"("name")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "game_character" (
	"name" VARCHAR,
	"hp" INTEGER,
	"attaque" INTEGER,
	"defense" INTEGER,
	PRIMARY KEY("name")
);

CREATE TABLE IF NOT EXISTS "difficulte" (
	"lap" INTEGER,
	"health_multiplier" NUMERIC,
	"attack_multiplier" NUMERIC,
	"defense_multiplier" NUMERIC,
	"item_multiplier" NUMERIC,
	PRIMARY KEY("lap")
);

CREATE TABLE IF NOT EXISTS "save" (
	"player_name" VARCHAR,
	"score" INTEGER,
	"vague_actuelle" INTEGER,
	"monstre" VARCHAR,
	"lap" INTEGER,
	PRIMARY KEY("player_name"),
	FOREIGN KEY ("vague_actuelle") REFERENCES "vague"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("monstre") REFERENCES "monster"("name")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("lap") REFERENCES "difficulte"("lap")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "save_character" (
	"player_name" VARCHAR,
	"character_name" VARCHAR,
	PRIMARY KEY("player_name", "character_name"),
	FOREIGN KEY ("player_name") REFERENCES "save"("player_name")
	ON UPDATE NO ACTION ON DELETE CASCADE,
	FOREIGN KEY ("character_name") REFERENCES "game_character"("name")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "save_item" (
	"player_name" VARCHAR,
	"item_name" VARCHAR,
	PRIMARY KEY("player_name", "item_name"),
	FOREIGN KEY ("player_name") REFERENCES "save"("player_name")
	ON UPDATE NO ACTION ON DELETE CASCADE,
	FOREIGN KEY ("item_name") REFERENCES "item"("name")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "vague_save" (
	"player_name" VARCHAR,
	PRIMARY KEY("player_name"),
	FOREIGN KEY ("player_name") REFERENCES "save"("player_name")
	ON UPDATE NO ACTION ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS "player_score" (
	"player_name" VARCHAR,
	"score" NUMERIC,
	"high_score" NUMERIC,
	"date_partie" VARCHAR,
	"total_games" NUMERIC,
	PRIMARY KEY("player_name"),
	FOREIGN KEY ("player_name") REFERENCES "save"("player_name")
	ON UPDATE NO ACTION ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS "game_save_data" (
    "player_name" VARCHAR PRIMARY KEY,
    "payload" TEXT NOT NULL,
    FOREIGN KEY ("player_name") REFERENCES "save"("player_name")
    ON UPDATE NO ACTION ON DELETE CASCADE
);


INSERT OR IGNORE INTO "rarete" ("name", "drop_rate") VALUES
	('Commune', 50),
	('Peu commune', 30),
	('Rare', 15),
	('Épique', 4),
	('Légendaire', 1);

INSERT OR IGNORE INTO "item" ("name", "item_type", "rarete", "effect") VALUES
	('Potion', 'Consommable', 'Commune', 'Restaurer 25 points de vie'),
	('Grande potion', 'Consommable', 'Peu commune', 'Restaurer 50 points de vie'),
	('Épée courte', 'Arme', 'Commune', 'Augmenter l attaque de 5'),
	('Épée longue', 'Arme', 'Rare', 'Augmenter l attaque de 12'),
	('Bouclier', 'Armure', 'Peu commune', 'Augmenter la défense de 8'),
	('Armure légère', 'Armure', 'Rare', 'Augmenter la défense de 15'),
	('Amulette du courage', 'Relique', 'Épique', 'Augmenter l attaque de 20'),
	('Cristal ancien', 'Relique', 'Légendaire', 'Augmenter l attaque et la défense de 25');

INSERT OR IGNORE INTO "monster" ("name", "attaque", "defense", "hp", "drop_item") VALUES
	('Slime', 8, 3, 30, 'Potion'),
	('Gobelin', 12, 5, 45, 'Épée courte'),
	('Chauve-souris', 10, 4, 35, 'Grande potion'),
	('Squelette', 15, 8, 55, 'Bouclier'),
	('Orc', 20, 12, 80, 'Épée longue'),
	('Golem', 18, 20, 120, 'Armure légère'),
	('Démon mineur', 25, 15, 100, 'Amulette du courage'),
	('Dragon', 40, 30, 250, 'Cristal ancien');

INSERT OR IGNORE INTO "vague" ("id", "start_number", "end_number", "monster") VALUES
	(1, 1, 5, 'Slime'),
	(2, 6, 10, 'Gobelin'),
	(3, 11, 15, 'Chauve-souris'),
	(4, 16, 20, 'Squelette'),
	(5, 21, 25, 'Orc'),
	(6, 26, 30, 'Golem'),
	(7, 31, 35, 'Démon mineur'),
	(8, 36, 40, 'Dragon');

INSERT OR IGNORE INTO "game_character" ("name", "hp", "attaque", "defense") VALUES
	('Guerrier', 120, 18, 15),
	('Magicien', 80, 28, 8),
	('Archer', 95, 22, 10),
	('Paladin', 110, 16, 20),
	('Assassin', 85, 30, 7);

INSERT OR IGNORE INTO "difficulte" ("lap", "health_multiplier", "attack_multiplier", "defense_multiplier", "item_multiplier") VALUES
	(1, 1.0, 1.0, 1.0, 1.0),
	(2, 1.25, 1.15, 1.10, 1.10),
	(3, 1.50, 1.30, 1.20, 1.20),
	(4, 1.75, 1.45, 1.30, 1.30),
	(5, 2.00, 1.60, 1.40, 1.40);

