# gui.shared.skill_parameters.skills_packers runtime API

- Module: gui.shared.skill_parameters.skills_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:30Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.shared.skill_parameters.skills_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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
  "attribute_count": 34, 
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
  "attribute_count": 13, 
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
  "attribute_count": 11, 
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
  "callable": true
}

### gui.shared.skill_parameters.skills_packers._packEnemyShotPredictor

- Kind: function
- Signature: (descrArgs, skillLevel, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.skill_parameters.skills_packers._packGunnerRancorous

- Kind: function
- Signature: (descrArgs, skillLevel, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.skill_parameters.skills_packers._parkSixthSense

- Kind: function
- Signature: (descrArgs, skillLevel, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.skill_parameters.skills_packers.packBase

- Kind: function
- Signature: (descrArgs, skillLevel, *args, **kwargs)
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

- gui.shared.skill_parameters.skills_packers.Color — INHERITS → enum.Enum (Runtime class __bases__)
- gui.shared.skill_parameters.skills_packers.PerkImpactType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.shared.skill_parameters.skills_packers.SKILLS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.skill_parameters.skills_packers — IMPORTS → gui.shared.skill_parameters.formatters (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:30Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 4 relationships.
