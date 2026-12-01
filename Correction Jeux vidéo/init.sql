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
