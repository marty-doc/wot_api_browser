# gui.shared.skill_parameters.skills_packers runtime API

- Module: gui.shared.skill_parameters.skills_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:36Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.shared.skill_parameters.skills_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "Color", 
    "MAX_SKILL_LEVEL", 
    "PerkImpactType", 
    "SKILLS", 
    "TYPE_CHECKING", 
    "_packBadRoadsKing", 
    "_packEnemyShotPredictor", 
    "_packGunnerRancorous", 
    "_parkSixthSense", 
    "absolute_import", 
    "formatters", 
    "g_skillPackers", 
    "packBase"
  ]
}

### gui.shared.skill_parameters.skills_packers.Color

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BLACKREAL", 
    "BLUEBOOSTER", 
    "BLUETEAMKILLER", 
    "BOND", 
    "BROWN", 
    "CREAM", 
    "CRED", 
    "GOLD", 
    "GREEN", 
    "GREENBRIGHT", 
    "GREENDARK", 
    "ORANGE", 
    "PAR", 
    "PARSECONDARY", 
    "PARTERTIARY", 
    "PROM", 
    "RED", 
    "REDDARK", 
    "WHITE", 
    "WHITEORANGE", 
    "WHITEREAL", 
    "WHITESPANISH", 
    "YELLOW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.shared.skill_parameters.skills_packers.MAX_SKILL_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.skill_parameters.skills_packers.PerkImpactType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "NEUTRAL", 
    "POSITIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.shared.skill_parameters.skills_packers.SKILLS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BROTHERHOOD", 
    "CAMOUFLAGE", 
    "COMMANDER_ENEMY_SHOT_PREDICTOR", 
    "COMMANDER_SIXTH_SENSE", 
    "COMMANDER_TUTOR", 
    "DRIVER_BAD_ROADS_KING", 
    "GUNNER_ARMORER", 
    "GUNNER_RANCOROUS", 
    "REPAIR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.skill_parameters.skills_packers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.shared.skill_parameters.skills_packers._packBadRoadsKing

- Kind: function
- Signature: (descrArgs, skillLevel, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "descrArgs", 
      "skillLevel"
    ], 
    "code_flags": 16399, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/skill_parameters/skills_packers.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.skill_parameters.skills_packers._packEnemyShotPredictor

- Kind: function
- Signature: (descrArgs, skillLevel, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "descrArgs", 
      "skillLevel"
    ], 
    "code_flags": 16399, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/skill_parameters/skills_packers.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.skill_parameters.skills_packers._packGunnerRancorous

- Kind: function
- Signature: (descrArgs, skillLevel, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "descrArgs", 
      "skillLevel"
    ], 
    "code_flags": 16399, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/skill_parameters/skills_packers.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.skill_parameters.skills_packers._parkSixthSense

- Kind: function
- Signature: (descrArgs, skillLevel, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "descrArgs", 
      "skillLevel"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/skill_parameters/skills_packers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.skill_parameters.skills_packers.packBase

- Kind: function
- Signature: (descrArgs, skillLevel, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "descrArgs", 
      "skillLevel"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/skill_parameters/skills_packers.py", 
    "first_line": 15, 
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

- gui.shared.skill_parameters.skills_packers.Color — INHERITS → enum.Enum (Runtime class __bases__)
- gui.shared.skill_parameters.skills_packers.PerkImpactType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.shared.skill_parameters.skills_packers.SKILLS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.skill_parameters.skills_packers — IMPORTS → gui.shared.skill_parameters.formatters (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:36Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 4 relationships.
