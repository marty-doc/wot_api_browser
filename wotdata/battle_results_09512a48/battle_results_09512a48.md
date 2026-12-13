# battle_results runtime API

- Module: battle_results
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:33Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### battle_results

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_BONUS_TYPE_TO_SM_TYPE_BATTLE_RESULT", 
    "BATTLE_PASS_RESULTS", 
    "BATTLE_RESULTS", 
    "ENTRY_TYPE", 
    "MergeDictPacker", 
    "Meta", 
    "PATH_TO_CONFIG", 
    "POSSIBLE_TYPES", 
    "absolute_import", 
    "battle_results_common", 
    "battle_results_constants", 
    "battle_royale", 
    "frontline", 
    "g_config", 
    "getAllIntergatedGameModes", 
    "getBattleResultsNames", 
    "getBattleResultsSysMsgType", 
    "importlib", 
    "init", 
    "maps_training", 
    "packClientBattleResults", 
    "random", 
    "ranked", 
    "setBattleResultsConfig", 
    "unpackClientBattleResults", 
    "viewitems"
  ]
}

### battle_results.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### battle_results.ENTRY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ACCOUNT_ALL", 
    "ACCOUNT_SELF", 
    "ALL", 
    "COMMON", 
    "PLAYER_INFO", 
    "SERVER", 
    "VEHICLE_ALL", 
    "VEHICLE_SELF"
  ], 
  "bases": []
}

### battle_results.MergeDictPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "merge", 
    "meta", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_results.MergeDictPacker.merge

- Kind: method
- Signature: (self, pack)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.MergeDictPacker"
}

### battle_results.MergeDictPacker.meta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.MergeDictPacker"
}

### battle_results.MergeDictPacker.pack

- Kind: method
- Signature: (self, dataDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.MergeDictPacker"
}

### battle_results.MergeDictPacker.unpack

- Kind: method
- Signature: (self, dataList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.MergeDictPacker"
}

### battle_results.Meta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_Meta__initDefaults", 
    "defaults", 
    "getDataByName", 
    "getDefaultValue", 
    "getDefaultValueByName", 
    "indexOf", 
    "meta", 
    "nameOf", 
    "names"
  ], 
  "bases": [
    "DictPackers.DictPacker"
  ]
}

### battle_results.Meta._Meta__initDefaults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.Meta"
}

### battle_results.Meta.defaults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.Meta"
}

### battle_results.Meta.getDataByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.Meta"
}

### battle_results.Meta.getDefaultValue

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.Meta"
}

### battle_results.Meta.getDefaultValueByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.Meta"
}

### battle_results.Meta.indexOf

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.Meta"
}

### battle_results.Meta.meta

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.Meta"
}

### battle_results.Meta.nameOf

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.Meta"
}

### battle_results.Meta.names

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.Meta"
}

### battle_results.getAllIntergatedGameModes

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_results.getBattleResultsNames

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_results.getBattleResultsSysMsgType

- Kind: function
- Signature: (bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_results.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_results.packClientBattleResults

- Kind: function
- Signature: (data, bonusType, packingType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_results.setBattleResultsConfig

- Kind: function
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_results.unpackClientBattleResults

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_results.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_results.MergeDictPacker — DECLARES_METHOD → battle_results.MergeDictPacker.merge (Runtime class dictionary)
- battle_results.MergeDictPacker — DECLARES_METHOD → battle_results.MergeDictPacker.meta (Runtime class dictionary)
- battle_results.MergeDictPacker — DECLARES_METHOD → battle_results.MergeDictPacker.pack (Runtime class dictionary)
- battle_results.MergeDictPacker — DECLARES_METHOD → battle_results.MergeDictPacker.unpack (Runtime class dictionary)
- battle_results.MergeDictPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_results.Meta — DECLARES_METHOD → battle_results.Meta._Meta__initDefaults (Runtime class dictionary)
- battle_results.Meta — DECLARES_METHOD → battle_results.Meta.defaults (Runtime class dictionary)
- battle_results.Meta — DECLARES_METHOD → battle_results.Meta.getDataByName (Runtime class dictionary)
- battle_results.Meta — DECLARES_METHOD → battle_results.Meta.getDefaultValue (Runtime class dictionary)
- battle_results.Meta — DECLARES_METHOD → battle_results.Meta.getDefaultValueByName (Runtime class dictionary)
- battle_results.Meta — DECLARES_METHOD → battle_results.Meta.indexOf (Runtime class dictionary)
- battle_results.Meta — DECLARES_METHOD → battle_results.Meta.meta (Runtime class dictionary)
- battle_results.Meta — DECLARES_METHOD → battle_results.Meta.nameOf (Runtime class dictionary)
- battle_results.Meta — DECLARES_METHOD → battle_results.Meta.names (Runtime class dictionary)
- battle_results.Meta — INHERITS → DictPackers.DictPacker (Runtime class __bases__)
- battle_results — IMPORTS → battle_results.battle_results_common (Runtime module namespace reference)
- battle_results — IMPORTS → battle_results.battle_results_constants (Runtime module namespace reference)
- battle_results — IMPORTS → battle_results.battle_royale (Runtime module namespace reference)
- battle_results — IMPORTS → battle_results.frontline (Runtime module namespace reference)
- battle_results — IMPORTS → battle_results.maps_training (Runtime module namespace reference)
- battle_results — IMPORTS → battle_results.random (Runtime module namespace reference)
- battle_results — IMPORTS → battle_results.ranked (Runtime module namespace reference)
- battle_results — IMPORTS → importlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:48Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 23 relationships.
