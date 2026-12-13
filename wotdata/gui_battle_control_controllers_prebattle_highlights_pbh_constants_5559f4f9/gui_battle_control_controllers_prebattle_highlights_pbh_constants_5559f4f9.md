# gui.battle_control.controllers.prebattle_highlights.pbh_constants runtime API

- Module: gui.battle_control.controllers.prebattle_highlights.pbh_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:20Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.prebattle_highlights.pbh_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "MARKER_X_FACTOR", 
    "MARKER_Y_FACTOR", 
    "TANK_CAMERA_TEMPLATE", 
    "TANK_POS_TEMPLATE", 
    "TANK_SIZE_LOWER_BOUNDS", 
    "TankSizes", 
    "absolute_import"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER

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

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.MARKER_X_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.MARKER_Y_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.TANK_CAMERA_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.TANK_POS_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.prebattle_highlights.pbh_constants.TankSizes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BIG", 
    "MEDIUM", 
    "ORDERED_SIZES", 
    "SMALL"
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

- gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_constants.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_constants.TankSizes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:10Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 8 relationships.
