# gui.shared.skill_parameters runtime API

- Module: gui.shared.skill_parameters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:30Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.shared.skill_parameters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "SKILLS", 
    "absolute_import", 
    "formatters", 
    "skills_packers"
  ]
}

### gui.shared.skill_parameters.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.skill_parameters.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.skill_parameters.CONST_CONTAINER"
}

### gui.shared.skill_parameters.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.skill_parameters.CONST_CONTAINER"
}

### gui.shared.skill_parameters.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.skill_parameters.CONST_CONTAINER"
}

### gui.shared.skill_parameters.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.skill_parameters.CONST_CONTAINER"
}

### gui.shared.skill_parameters.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.skill_parameters.CONST_CONTAINER"
}

### gui.shared.skill_parameters.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.skill_parameters.CONST_CONTAINER"
}

### gui.shared.skill_parameters.SKILLS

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.skill_parameters.CONST_CONTAINER — DECLARES_METHOD → gui.shared.skill_parameters.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.skill_parameters.CONST_CONTAINER — DECLARES_METHOD → gui.shared.skill_parameters.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.skill_parameters.CONST_CONTAINER — DECLARES_METHOD → gui.shared.skill_parameters.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.skill_parameters.CONST_CONTAINER — DECLARES_METHOD → gui.shared.skill_parameters.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.skill_parameters.CONST_CONTAINER — DECLARES_METHOD → gui.shared.skill_parameters.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.skill_parameters.CONST_CONTAINER — DECLARES_METHOD → gui.shared.skill_parameters.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.skill_parameters.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.skill_parameters.SKILLS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.skill_parameters — IMPORTS → gui.shared.skill_parameters.formatters (Runtime module namespace reference)
- gui.shared.skill_parameters — IMPORTS → gui.shared.skill_parameters.skills_packers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:30Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 10 relationships.
