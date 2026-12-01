# Untitled diagram documentation
## Summary

- [Introduction](#introduction)
- [Database Type](#database-type)
- [Table Structure](#table-structure)
	- [rarete](#rarete)
	- [item](#item)
	- [monster](#monster)
	- [vague](#vague)
	- [game_character](#game_character)
	- [difficulte](#difficulte)
	- [save](#save)
	- [save_character](#save_character)
	- [save_item](#save_item)
	- [vague_save](#vague_save)
	- [player_score](#player_score)
- [Relationships](#relationships)
- [Database Diagram](#database-diagram)

## Introduction

## Database type

- **Database system:** SQLite
## Table structure

### rarete

| Name          | Type         | Settings    | References | Note |
| ------------- | ------------ | ----------- | ---------- | ---- |
| **name**      | VARCHAR(255) | 🔑 PK, null |            |      |
| **drop_rate** | INTEGER      | null        |            |      | 


### item

| Name          | Type         | Settings    | References            | Note |
| ------------- | ------------ | ----------- | --------------------- | ---- |
| **name**      | VARCHAR(255) | 🔑 PK, null |                       |      |
| **item_type** | VARCHAR(255) | null        |                       |      |
| **rarete**    | VARCHAR(255) | null        | fk_item_rarete_rarete |      |
| **effect**    | VARCHAR(255) | null        |                       |      | 


### monster

| Name          | Type         | Settings    | References                | Note |
| ------------- | ------------ | ----------- | ------------------------- | ---- |
| **name**      | VARCHAR(255) | 🔑 PK, null |                           |      |
| **attaque**   | INTEGER      | null        |                           |      |
| **defense**   | INTEGER      | null        |                           |      |
| **hp**        | INTEGER      | null        |                           |      |
| **drop_item** | VARCHAR(255) | null        | fk_monster_drop_item_item |      | 


### vague

| Name             | Type         | Settings                   | References               | Note |
| ---------------- | ------------ | -------------------------- | ------------------------ | ---- |
| **id**           | INTEGER      | 🔑 PK, null, autoincrement |                          |      |
| **start_number** | INTEGER      | null                       |                          |      |
| **end_number**   | INTEGER      | not null                   |                          |      |
| **monster**      | VARCHAR(255) | null                       | fk_vague_monster_monster |      | 


### game_character

| Name        | Type         | Settings    | References | Note |
| ----------- | ------------ | ----------- | ---------- | ---- |
| **name**    | VARCHAR(255) | 🔑 PK, null |            |      |
| **hp**      | INTEGER      | null        |            |      |
| **attaque** | INTEGER      | null        |            |      |
| **defense** | INTEGER      | null        |            |      | 


### difficulte

| Name                   | Type         | Settings    | References | Note |
| ---------------------- | ------------ | ----------- | ---------- | ---- |
| **lap**                | INTEGER      | 🔑 PK, null |            |      |
| **health_multiplier**  | NUMERIC(5,2) | null        |            |      |
| **attack_multiplier**  | NUMERIC(5,2) | null        |            |      |
| **defense_multiplier** | NUMERIC(5,2) | null        |            |      |
| **item_multiplier**    | NUMERIC(5,2) | null        |            |      | 


### save

| Name               | Type         | Settings    | References                   | Note |
| ------------------ | ------------ | ----------- | ---------------------------- | ---- |
| **player_name**    | VARCHAR(255) | 🔑 PK, null |                              |      |
| **score**          | INTEGER      | null        |                              |      |
| **vague_actuelle** | INTEGER      | null        | fk_save_vague_actuelle_vague |      |
| **monstre**        | VARCHAR(255) | null        | fk_save_monstre_monster      |      |
| **lap**            | INTEGER      | null        | fk_save_lap_difficulte       |      | 


### save_character

| Name               | Type         | Settings    | References                                      | Note |
| ------------------ | ------------ | ----------- | ----------------------------------------------- | ---- |
| **player_name**    | VARCHAR(255) | 🔑 PK, null | fk_save_character_player_name_save              |      |
| **character_name** | VARCHAR(255) | 🔑 PK, null | fk_save_character_character_name_game_character |      | 


### save_item

| Name            | Type         | Settings    | References                    | Note |
| --------------- | ------------ | ----------- | ----------------------------- | ---- |
| **player_name** | VARCHAR(255) | 🔑 PK, null | fk_save_item_player_name_save |      |
| **item_name**   | VARCHAR(255) | 🔑 PK, null | fk_save_item_item_name_item   |      | 


### vague_save

| Name            | Type         | Settings    | References                     | Note |
| --------------- | ------------ | ----------- | ------------------------------ | ---- |
| **player_name** | VARCHAR(255) | 🔑 PK, null | fk_vague_save_player_name_save |      | 


### player_score

| Name            | Type         | Settings    | References                       | Note |
| --------------- | ------------ | ----------- | -------------------------------- | ---- |
| **player_name** | VARCHAR(255) | 🔑 PK, null | fk_player_score_player_name_save |      |
| **score**       | NUMERIC      | null        |                                  |      |
| **high_score**  | NUMERIC      | null        |                                  |      |
| **date_partie** | VARCHAR(255) | null        |                                  |      |
| **total_games** | NUMERIC      | null        |                                  |      | 


## Relationships

- **item to rarete**: many_to_one
- **monster to item**: many_to_one
- **vague to monster**: many_to_one
- **save to vague**: many_to_one
- **save to monster**: many_to_one
- **save to difficulte**: many_to_one
- **save_character to save**: many_to_one
- **save_character to game_character**: many_to_one
- **save_item to save**: many_to_one
- **save_item to item**: many_to_one
- **vague_save to save**: many_to_one
- **player_score to save**: many_to_one

## Database Diagram

```mermaid
erDiagram
	item }o--|| rarete : references
	monster }o--|| item : references
	vague }o--|| monster : references
	save }o--|| vague : references
	save }o--|| monster : references
	save }o--|| difficulte : references
	save_character }o--|| save : references
	save_character }o--|| game_character : references
	save_item }o--|| save : references
	save_item }o--|| item : references
	vague_save }o--|| save : references
	player_score }o--|| save : references

	rarete {
		VARCHAR(255) name
		INTEGER drop_rate
	}

	item {
		VARCHAR(255) name
		VARCHAR(255) item_type
		VARCHAR(255) rarete
		VARCHAR(255) effect
	}

	monster {
		VARCHAR(255) name
		INTEGER attaque
		INTEGER defense
		INTEGER hp
		VARCHAR(255) drop_item
	}

	vague {
		INTEGER id
		INTEGER start_number
		INTEGER end_number
		VARCHAR(255) monster
	}

	game_character {
		VARCHAR(255) name
		INTEGER hp
		INTEGER attaque
		INTEGER defense
	}

	difficulte {
		INTEGER lap
		NUMERIC(5,2) health_multiplier
		NUMERIC(5,2) attack_multiplier
		NUMERIC(5,2) defense_multiplier
		NUMERIC(5,2) item_multiplier
	}

	save {
		VARCHAR(255) player_name
		INTEGER score
		INTEGER vague_actuelle
		VARCHAR(255) monstre
		INTEGER lap
	}

	save_character {
		VARCHAR(255) player_name
		VARCHAR(255) character_name
	}

	save_item {
		VARCHAR(255) player_name
		VARCHAR(255) item_name
	}

	vague_save {
		VARCHAR(255) player_name
	}

	player_score {
		VARCHAR(255) player_name
		NUMERIC score
		NUMERIC high_score
		VARCHAR(255) date_partie
		NUMERIC total_games
	}
```