# helpers.bots runtime API

- Module: helpers.bots
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:13Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### helpers.bots

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BotNamingType", 
    "IS_DEVELOPMENT", 
    "LocalizableBotName", 
    "_BOT_MASTER_NAME_FORMAT", 
    "_DEV_PREFIX_FORMAT_CREW", 
    "_DEV_PREFIX_FORMAT_CUSTOM", 
    "_DEV_PREFIX_FORMAT_VEHICLE", 
    "_NAME_FORMAT_CREW", 
    "_NAME_FORMAT_CREW_WINBACK", 
    "_WINBACK_ENGLISH_CREW_CODES", 
    "_removeSpecialSymbols", 
    "absolute_import", 
    "getLanguageCode", 
    "i18n", 
    "preprocessBotName", 
    "tankmen", 
    "unicodedata", 
    "vehicles"
  ]
}

### helpers.bots.ARENA_BONUS_TYPE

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

### helpers.bots.BotNamingType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CONFIG_TYPE", 
    "CREW_MEMBER", 
    "CUSTOM", 
    "DEFAULT", 
    "MASTER", 
    "VEHICLE_MODEL", 
    "_descriptions", 
    "_parseDict", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.bots.BotNamingType.parse

- Kind: method
- Signature: (cls, typeString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bots.BotNamingType", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "typeString"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.bots.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### helpers.bots.LocalizableBotName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CONFIGS", 
    "create", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.bots.LocalizableBotName.create

- Kind: method
- Signature: (namingType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bots.LocalizableBotName", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "namingType"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4728, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### helpers.bots.LocalizableBotName.parse

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.bots.LocalizableBotName", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.bots._BOT_MASTER_NAME_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.bots._DEV_PREFIX_FORMAT_CREW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.bots._DEV_PREFIX_FORMAT_CUSTOM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.bots._DEV_PREFIX_FORMAT_VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.bots._NAME_FORMAT_CREW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.bots._removeSpecialSymbols

- Kind: function
- Signature: (unicodeStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "unicodeStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/bots.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.bots.getLanguageCode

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.bots.preprocessBotName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/helpers/bots.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- helpers.bots.BotNamingType — DECLARES_METHOD → helpers.bots.BotNamingType.parse (Runtime class dictionary)
- helpers.bots.BotNamingType — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.bots.LocalizableBotName — DECLARES_METHOD → helpers.bots.LocalizableBotName.create (Runtime class dictionary)
- helpers.bots.LocalizableBotName — DECLARES_METHOD → helpers.bots.LocalizableBotName.parse (Runtime class dictionary)
- helpers.bots.LocalizableBotName — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.bots — IMPORTS → helpers.i18n (Runtime module namespace reference)
- helpers.bots — IMPORTS → items.tankmen (Runtime module namespace reference)
- helpers.bots — IMPORTS → items.vehicles (Runtime module namespace reference)
- helpers.bots — IMPORTS → unicodedata (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:13Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 9 relationships.
