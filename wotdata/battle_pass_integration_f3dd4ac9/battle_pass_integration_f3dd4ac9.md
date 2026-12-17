# battle_pass_integration runtime API

- Module: battle_pass_integration
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:45Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### battle_pass_integration

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_BONUS_TYPE_NAMES", 
    "BattlePassIntegrationBattleRoyale", 
    "BattlePassIntegrationComp7", 
    "BattlePassIntegrationComp7Base", 
    "BattlePassIntegrationComp7Light", 
    "BattlePassIntegrationEpicBattle", 
    "BattlePassIntegrationInterface", 
    "BattlePassIntegrationRandom", 
    "BpPointsSettings", 
    "NON_VEH_CD", 
    "SoftException", 
    "TYPE_CHECKING", 
    "_BATTLEPASS_BY_GAMEMODE", 
    "absolute_import", 
    "copy", 
    "getAllIntergatedGameModes", 
    "getBattlePassByGameMode", 
    "namedtuple", 
    "vehicles"
  ]
}

### battle_pass_integration.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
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

### battle_pass_integration.BattlePassIntegrationBattleRoyale

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_checkBattleRoyalePointsSequence", 
    "calculatePointsSettings", 
    "twinBonusType", 
    "validatePoints"
  ], 
  "bases": [
    "battle_pass_integration.BattlePassIntegrationRandom"
  ]
}

### battle_pass_integration.BattlePassIntegrationBattleRoyale._checkBattleRoyalePointsSequence

- Kind: method
- Signature: (points, thresholdTargetCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_integration.BattlePassIntegrationBattleRoyale", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "points", 
      "thresholdTargetCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_integration.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_integration.BattlePassIntegrationBattleRoyale.calculatePointsSettings

- Kind: method
- Signature: (self, storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_integration.BattlePassIntegrationBattleRoyale", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "storage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_integration.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_integration.BattlePassIntegrationBattleRoyale.validatePoints

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_integration.BattlePassIntegrationBattleRoyale", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_integration.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_integration.BattlePassIntegrationComp7

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "battle_pass_integration.BattlePassIntegrationComp7Base"
  ]
}

### battle_pass_integration.BattlePassIntegrationComp7Base

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "calculatePointsSettings"
  ], 
  "bases": [
    "battle_pass_integration.BattlePassIntegrationRandom"
  ]
}

### battle_pass_integration.BattlePassIntegrationComp7Base.calculatePointsSettings

- Kind: method
- Signature: (self, storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_integration.BattlePassIntegrationComp7Base", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "storage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_integration.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_integration.BattlePassIntegrationComp7Light

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "battle_pass_integration.BattlePassIntegrationComp7Base"
  ]
}

### battle_pass_integration.BattlePassIntegrationEpicBattle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "calculatePointsSettings", 
    "validatePoints"
  ], 
  "bases": [
    "battle_pass_integration.BattlePassIntegrationRandom"
  ]
}

### battle_pass_integration.BattlePassIntegrationEpicBattle.calculatePointsSettings

- Kind: method
- Signature: (self, storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_integration.BattlePassIntegrationEpicBattle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "storage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_integration.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_integration.BattlePassIntegrationEpicBattle.validatePoints

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_integration.BattlePassIntegrationEpicBattle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_integration.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_integration.BattlePassIntegrationInterface

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "calculatePointsSettings", 
    "getTeamSize", 
    "validatePoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_pass_integration.BattlePassIntegrationInterface.calculatePointsSettings

- Kind: method
- Signature: (self, storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_integration.BattlePassIntegrationInterface", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "storage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_integration.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_integration.BattlePassIntegrationInterface.getTeamSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_integration.BattlePassIntegrationInterface", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_integration.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_integration.BattlePassIntegrationInterface.validatePoints

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_integration.BattlePassIntegrationInterface", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_integration.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_integration.BattlePassIntegrationRandom

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "bonusType", 
    "bonusTypeName", 
    "calculatePointsSettings", 
    "getTeamSize", 
    "teamSize", 
    "validatePoints"
  ], 
  "bases": [
    "battle_pass_integration.BattlePassIntegrationInterface"
  ]
}

### battle_pass_integration.BattlePassIntegrationRandom.calculatePointsSettings

- Kind: method
- Signature: (self, storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_integration.BattlePassIntegrationRandom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "storage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_integration.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_integration.BattlePassIntegrationRandom.getTeamSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_integration.BattlePassIntegrationRandom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_integration.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_integration.BattlePassIntegrationRandom.validatePoints

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_integration.BattlePassIntegrationRandom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_integration.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_integration.BpPointsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BpPointsSettings(vehTypeCompDescr, isWinner, rank)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isWinner", 
    "rank", 
    "vehTypeCompDescr"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### battle_pass_integration.BpPointsSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_integration.BpPointsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_integration.BpPointsSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BpPointsSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battle_pass_integration.BpPointsSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_integration.BpPointsSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BpPointsSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battle_pass_integration.BpPointsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battle_pass_integration.BpPointsSettings.isWinner

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_integration.BpPointsSettings"
}

### battle_pass_integration.BpPointsSettings.rank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_integration.BpPointsSettings"
}

### battle_pass_integration.BpPointsSettings.vehTypeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_integration.BpPointsSettings"
}

### battle_pass_integration.NON_VEH_CD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_pass_integration.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### battle_pass_integration.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_pass_integration.copy

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_integration.getAllIntergatedGameModes

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_integration.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_integration.getBattlePassByGameMode

- Kind: function
- Signature: (arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_integration.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_integration.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_pass_integration.BattlePassIntegrationBattleRoyale — DECLARES_METHOD → battle_pass_integration.BattlePassIntegrationBattleRoyale._checkBattleRoyalePointsSequence (Runtime class dictionary)
- battle_pass_integration.BattlePassIntegrationBattleRoyale — DECLARES_METHOD → battle_pass_integration.BattlePassIntegrationBattleRoyale.calculatePointsSettings (Runtime class dictionary)
- battle_pass_integration.BattlePassIntegrationBattleRoyale — DECLARES_METHOD → battle_pass_integration.BattlePassIntegrationBattleRoyale.validatePoints (Runtime class dictionary)
- battle_pass_integration.BattlePassIntegrationBattleRoyale — INHERITS → battle_pass_integration.BattlePassIntegrationRandom (Runtime class __bases__)
- battle_pass_integration.BattlePassIntegrationComp7Base — DECLARES_METHOD → battle_pass_integration.BattlePassIntegrationComp7Base.calculatePointsSettings (Runtime class dictionary)
- battle_pass_integration.BattlePassIntegrationComp7Base — INHERITS → battle_pass_integration.BattlePassIntegrationRandom (Runtime class __bases__)
- battle_pass_integration.BattlePassIntegrationComp7Light — INHERITS → battle_pass_integration.BattlePassIntegrationComp7Base (Runtime class __bases__)
- battle_pass_integration.BattlePassIntegrationComp7 — INHERITS → battle_pass_integration.BattlePassIntegrationComp7Base (Runtime class __bases__)
- battle_pass_integration.BattlePassIntegrationEpicBattle — DECLARES_METHOD → battle_pass_integration.BattlePassIntegrationEpicBattle.calculatePointsSettings (Runtime class dictionary)
- battle_pass_integration.BattlePassIntegrationEpicBattle — DECLARES_METHOD → battle_pass_integration.BattlePassIntegrationEpicBattle.validatePoints (Runtime class dictionary)
- battle_pass_integration.BattlePassIntegrationEpicBattle — INHERITS → battle_pass_integration.BattlePassIntegrationRandom (Runtime class __bases__)
- battle_pass_integration.BattlePassIntegrationInterface — DECLARES_METHOD → battle_pass_integration.BattlePassIntegrationInterface.calculatePointsSettings (Runtime class dictionary)
- battle_pass_integration.BattlePassIntegrationInterface — DECLARES_METHOD → battle_pass_integration.BattlePassIntegrationInterface.getTeamSize (Runtime class dictionary)
- battle_pass_integration.BattlePassIntegrationInterface — DECLARES_METHOD → battle_pass_integration.BattlePassIntegrationInterface.validatePoints (Runtime class dictionary)
- battle_pass_integration.BattlePassIntegrationInterface — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_pass_integration.BattlePassIntegrationRandom — DECLARES_METHOD → battle_pass_integration.BattlePassIntegrationRandom.calculatePointsSettings (Runtime class dictionary)
- battle_pass_integration.BattlePassIntegrationRandom — DECLARES_METHOD → battle_pass_integration.BattlePassIntegrationRandom.getTeamSize (Runtime class dictionary)
- battle_pass_integration.BattlePassIntegrationRandom — DECLARES_METHOD → battle_pass_integration.BattlePassIntegrationRandom.validatePoints (Runtime class dictionary)
- battle_pass_integration.BattlePassIntegrationRandom — INHERITS → battle_pass_integration.BattlePassIntegrationInterface (Runtime class __bases__)
- battle_pass_integration.BpPointsSettings — DECLARES_METHOD → battle_pass_integration.BpPointsSettings._asdict (Runtime class dictionary)
- battle_pass_integration.BpPointsSettings — DECLARES_METHOD → battle_pass_integration.BpPointsSettings._make (Runtime class dictionary)
- battle_pass_integration.BpPointsSettings — DECLARES_METHOD → battle_pass_integration.BpPointsSettings._replace (Runtime class dictionary)
- battle_pass_integration.BpPointsSettings — DECLARES_PROPERTY → battle_pass_integration.BpPointsSettings.isWinner (Runtime property descriptor)
- battle_pass_integration.BpPointsSettings — DECLARES_PROPERTY → battle_pass_integration.BpPointsSettings.rank (Runtime property descriptor)
- battle_pass_integration.BpPointsSettings — DECLARES_PROPERTY → battle_pass_integration.BpPointsSettings.vehTypeCompDescr (Runtime property descriptor)
- battle_pass_integration.BpPointsSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battle_pass_integration.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- battle_pass_integration — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:45Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 28 relationships.
