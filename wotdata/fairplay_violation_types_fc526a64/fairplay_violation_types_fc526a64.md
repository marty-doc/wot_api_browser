# fairplay_violation_types runtime API

- Module: fairplay_violation_types
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:41Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### fairplay_violation_types

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BASE_VIOLATIONS", 
    "FAIRPLAY_EXCLUDED_ARENA_BONUS_TYPES", 
    "FAIRPLAY_VIOLATIONS_MASKS", 
    "FAIRPLAY_VIOLATIONS_NAMES", 
    "FairplayViolationType", 
    "FairplayViolations", 
    "IS_CLIENT", 
    "PENALTY_TYPES", 
    "R", 
    "ResMgr", 
    "SoftException", 
    "_CONFIG_FILE", 
    "_XML_NAMESPACE", 
    "_readViolations", 
    "absolute_import", 
    "getFairplayViolationLocale", 
    "getPenaltyTypeAndViolationName", 
    "getViolationTypesMask", 
    "getViolationsByMask", 
    "init", 
    "initViolationTypes"
  ]
}

### fairplay_violation_types.ARENA_BONUS_TYPE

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

### fairplay_violation_types.FairplayViolationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AFK", 
    "DESERTER", 
    "PRIORITY", 
    "SUICIDE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fairplay_violation_types.FairplayViolations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "AFK", 
    "AFK_NO_WARNING_MSG", 
    "BR_DESERTER", 
    "COMP7_DESERTER", 
    "COMP7_DESERTER_NO_WARNING_MSG", 
    "COMP7_LIGHT_DESERTER", 
    "DESERTER", 
    "EPIC_DESERTER", 
    "EVENT_AFK", 
    "EVENT_DESERTER", 
    "FUN_RANDOM_AFK", 
    "FUN_RANDOM_AFK_NO_WARNING_MSG", 
    "FUN_RANDOM_DESERTER", 
    "GRINCH_AFK", 
    "GRINCH_DESERTER", 
    "LS_AFK", 
    "LS_AFK_WARNING_MSG", 
    "LS_DESERTER", 
    "SUICIDE", 
    "_FairplayViolations__type2violations", 
    "_FairplayViolations__violation2type", 
    "getViolationType", 
    "getViolationsByType", 
    "setViolationType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fairplay_violation_types.FairplayViolations.getViolationType

- Kind: method
- Signature: (cls, violationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fairplay_violation_types.FairplayViolations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "violationName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/fairplay_violation_types.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fairplay_violation_types.FairplayViolations.getViolationsByType

- Kind: method
- Signature: (cls, violationType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fairplay_violation_types.FairplayViolations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "violationType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/fairplay_violation_types.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fairplay_violation_types.FairplayViolations.setViolationType

- Kind: method
- Signature: (cls, violationName, violationType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fairplay_violation_types.FairplayViolations", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "violationName", 
      "violationType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/fairplay_violation_types.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fairplay_violation_types.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### fairplay_violation_types.PENALTY_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BAN", 
    "PENALTY", 
    "WARNING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### fairplay_violation_types.ResMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addToCache", 
    "findFirstPathOccurrence", 
    "isInCache", 
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fairplay_violation_types.ResMgr.addToCache

- Kind: method
- Signature: (ftPath, xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fairplay_violation_types.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ftPath", 
      "xml"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fairplay_violation_types.ResMgr.findFirstPathOccurrence

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fairplay_violation_types.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "filePath", 
      "extensionsOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fairplay_violation_types.ResMgr.isInCache

- Kind: method
- Signature: (filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fairplay_violation_types.ResMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fairplay_violation_types.ResMgr.openSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fairplay_violation_types.ResMgr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "filepath", 
      "createIfMissing"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fairplay_violation_types.ResMgr.purge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fairplay_violation_types.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "resourceID", 
      "recurse"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fairplay_violation_types.SoftException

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

### fairplay_violation_types._CONFIG_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fairplay_violation_types._XML_NAMESPACE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fairplay_violation_types._readViolations

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/fairplay_violation_types.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fairplay_violation_types.getFairplayViolationLocale

- Kind: function
- Signature: (violationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "violationName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/fairplay_violation_types.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fairplay_violation_types.getPenaltyTypeAndViolationName

- Kind: function
- Signature: (fairplayViolations, banDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "fairplayViolations", 
      "banDuration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/fairplay_violation_types.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fairplay_violation_types.getViolationTypesMask

- Kind: function
- Signature: (violationsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "violationsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/fairplay_violation_types.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fairplay_violation_types.getViolationsByMask

- Kind: function
- Signature: (violationsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "violationsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/fairplay_violation_types.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fairplay_violation_types.init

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
    "filename": "scripts/common/fairplay_violation_types.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fairplay_violation_types.initViolationTypes

- Kind: function
- Signature: (violationTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "violationTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/fairplay_violation_types.py", 
    "first_line": 79, 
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

- fairplay_violation_types.FairplayViolationType — INHERITS → __builtin__.object (Runtime class __bases__)
- fairplay_violation_types.FairplayViolations — DECLARES_METHOD → fairplay_violation_types.FairplayViolations.getViolationType (Runtime class dictionary)
- fairplay_violation_types.FairplayViolations — DECLARES_METHOD → fairplay_violation_types.FairplayViolations.getViolationsByType (Runtime class dictionary)
- fairplay_violation_types.FairplayViolations — DECLARES_METHOD → fairplay_violation_types.FairplayViolations.setViolationType (Runtime class dictionary)
- fairplay_violation_types.FairplayViolations — INHERITS → __builtin__.object (Runtime class __bases__)
- fairplay_violation_types.PENALTY_TYPES — INHERITS → enum.Enum (Runtime class __bases__)
- fairplay_violation_types.ResMgr — DECLARES_METHOD → fairplay_violation_types.ResMgr.addToCache (Runtime class dictionary)
- fairplay_violation_types.ResMgr — DECLARES_METHOD → fairplay_violation_types.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- fairplay_violation_types.ResMgr — DECLARES_METHOD → fairplay_violation_types.ResMgr.isInCache (Runtime class dictionary)
- fairplay_violation_types.ResMgr — DECLARES_METHOD → fairplay_violation_types.ResMgr.openSection (Runtime class dictionary)
- fairplay_violation_types.ResMgr — DECLARES_METHOD → fairplay_violation_types.ResMgr.purge (Runtime class dictionary)
- fairplay_violation_types.ResMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- fairplay_violation_types.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:41Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 13 relationships.
