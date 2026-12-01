# Untitled Diagram documentation
## Summary

- [Introduction](#introduction)
- [Database Type](#database-type)
- [Table Structure](#table-structure)
	- [Character ](#character )
	- [Rareté ](#rareté )
	- [Monster ](#monster )
	- [Vague](#vague)
	- [Difficulté ](#difficulté )
	- [Score ](#score )
	- [Save ](#save )
	- [Item](#item)
- [Relationships](#relationships)
- [Database Diagram](#database-diagram)

## Introduction

## Database type

- **Database system:** SQLite
## Table structure

### Character 

| Name         | Type         | Settings        | References | Note |
| ------------ | ------------ | --------------- | ---------- | ---- |
| **name**     | VARCHAR(255) | 🔑 PK, not null |            |      |
| **hp**       | INTEGER      | null            |            |      |
| **attaque ** | INTEGER      | null            |            |      |
| **defense**  | INTEGER      | null            |            |      | 


### Rareté 

| Name           | Type         | Settings        | References           | Note |
| -------------- | ------------ | --------------- | -------------------- | ---- |
| **name**       | VARCHAR(255) | 🔑 PK, not null | fk_Rareté _name_Item |      |
| **drop_rate ** | INTEGER      | null            |                      |      | 


### Monster 

| Name         | Type         | Settings | References               | Note |
| ------------ | ------------ | -------- | ------------------------ | ---- |
| **name **    | VARCHAR(255) | null     |                          |      |
| **attaque ** | INTEGER      | null     |                          |      |
| **defense**  | INTEGER      | null     |                          |      |
| **hp **      | INTEGER      | null     |                          |      |
| **drop**     | VARCHAR(255) | null     | fk_Monster _drop_Rareté  |      | 


### Vague

| Name              | Type    | Settings            | References                | Note |
| ----------------- | ------- | ------------------- | ------------------------- | ---- |
| **start_number ** | INTEGER | null, autoincrement |                           |      |
| **end_number**    | INTEGER | null                |                           |      |
| **monster**       | INTEGER | null                | fk_Vague_monster_Monster  |      | 


### Difficulté 

| Name                   | Type    | Settings                       | References | Note |
| ---------------------- | ------- | ------------------------------ | ---------- | ---- |
| **lap**                | INTEGER | 🔑 PK, not null, autoincrement |            |      |
| **health_multiplier**  | NUMERIC | null                           |            |      |
| **attack_multiplier**  | NUMERIC | null                           |            |      |
| **defense_multiplier** | NUMERIC | null                           |            |      |
| **item_multiplier**    | NUMERIC | null                           |            |      | 


### Score 

| Name            | Type         | Settings        | References | Note |
| --------------- | ------------ | --------------- | ---------- | ---- |
| **player_name** | VARCHAR(255) | 🔑 PK, not null |            |      |
| **score**       | INTEGER      | null            |            |      | 


### Save 

| Name               | Type         | Settings        | References | Note |
| ------------------ | ------------ | --------------- | ---------- | ---- |
| **player_name **   | VARCHAR(255) | 🔑 PK, not null |            |      |
| **score **         | INTEGER      | null            |            |      |
| **vague_actuelle** | INTEGER      | null            |            |      |
| **equipe**         | VARCHAR(255) | null            |            |      |
| **monstre **       | VARCHAR(255) | null            |            |      |
| **iventaire **     | VARCHAR(255) | null            |            |      | 


### Item

| Name          | Type         | Settings        | References | Note |
| ------------- | ------------ | --------------- | ---------- | ---- |
| **name**      | VARCHAR(255) | 🔑 PK, not null |            |      |
| **item_type** | VARCHAR(255) | null            |            |      |
| **rareté**    | VARCHAR(255) | null            |            |      |
| **effect **   | TEXT(65535)  | null            |            |      | 


## Relationships

- **Vague to Monster **: one_to_one
- **Monster  to Rareté **: many_to_one
- **Rareté  to Item**: one_to_one

## Database Diagram

```mermaid
erDiagram
	Vague ||--|| Monster  : references
	Monster  }o--|| Rareté  : references
	Rareté  ||--|| Item : references

	Character  {
		VARCHAR(255) name
		INTEGER hp
		INTEGER attaque 
		INTEGER defense
	}

	Rareté  {
		VARCHAR(255) name
		INTEGER drop_rate 
	}

	Monster  {
		VARCHAR(255) name 
		INTEGER attaque 
		INTEGER defense
		INTEGER hp 
		VARCHAR(255) drop
	}

	Vague {
		INTEGER start_number 
		INTEGER end_number
		INTEGER monster
	}

	Difficulté  {
		INTEGER lap
		NUMERIC health_multiplier
		NUMERIC attack_multiplier
		NUMERIC defense_multiplier
		NUMERIC item_multiplier
	}

	Score  {
		VARCHAR(255) player_name
		INTEGER score
	}

	Save  {
		VARCHAR(255) player_name 
		INTEGER score 
		INTEGER vague_actuelle
		VARCHAR(255) equipe
		VARCHAR(255) monstre 
		VARCHAR(255) iventaire 
	}

	Item {
		VARCHAR(255) name
		VARCHAR(255) item_type
		VARCHAR(255) rareté
		TEXT(65535) effect 
	}
```