# comp7_common runtime API

- Module: comp7_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:20Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### comp7_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "PREBATTLE_TYPE", 
    "absolute_import", 
    "addArenaGuiTypesFromExtension", 
    "addBattleProgressCategory", 
    "addPrebattleTypesFromExtension", 
    "comp7_battle_mode", 
    "comp7_battle_results", 
    "comp7_constants", 
    "constants", 
    "initSquadCommonTypes", 
    "injectCommonConstants", 
    "injectConsts", 
    "injectSquadConsts", 
    "items"
  ]
}

### comp7_common.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### comp7_common.addArenaGuiTypesFromExtension

- Kind: function
- Signature: (extArenaGuiType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extArenaGuiType", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common.addBattleProgressCategory

- Kind: function
- Signature: (extBattleProgressCategory, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extBattleProgressCategory", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common.addPrebattleTypesFromExtension

- Kind: function
- Signature: (extPrebattleType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extPrebattleType", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common.initSquadCommonTypes

- Kind: function
- Signature: (extConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extConstants", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common.injectCommonConstants

- Kind: function
- Signature: (personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/common/comp7_core_constants.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common.injectConsts

- Kind: function
- Signature: (personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common/__init__.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common.injectSquadConsts

- Kind: function
- Signature: (personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common/__init__.py", 
    "first_line": 28, 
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

- comp7_common — IMPORTS → comp7_common.comp7_battle_mode (Runtime module namespace reference)
- comp7_common — IMPORTS → comp7_common.comp7_battle_results (Runtime module namespace reference)
- comp7_common — IMPORTS → comp7_common.comp7_constants (Runtime module namespace reference)
- comp7_common — IMPORTS → comp7_common.items (Runtime module namespace reference)
- comp7_common — IMPORTS → constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:20Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 5 relationships.
