# gui.game_control.gc_constants runtime API

- Module: gui.game_control.gc_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:03Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.game_control.gc_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BROWSER", 
    "CONST_CONTAINER", 
    "PROMO", 
    "absolute_import"
  ]
}

### gui.game_control.gc_constants.BROWSER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "SIZE", 
    "VIDEO_SIZE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.gc_constants.CONST_CONTAINER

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

### gui.game_control.gc_constants.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.gc_constants.CONST_CONTAINER"
}

### gui.game_control.gc_constants.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.gc_constants.CONST_CONTAINER"
}

### gui.game_control.gc_constants.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.gc_constants.CONST_CONTAINER"
}

### gui.game_control.gc_constants.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.gc_constants.CONST_CONTAINER"
}

### gui.game_control.gc_constants.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.gc_constants.CONST_CONTAINER"
}

### gui.game_control.gc_constants.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.gc_constants.CONST_CONTAINER"
}

### gui.game_control.gc_constants.PROMO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "TEMPLATE"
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

- gui.game_control.gc_constants.BROWSER — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.gc_constants.CONST_CONTAINER — DECLARES_METHOD → gui.game_control.gc_constants.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.game_control.gc_constants.CONST_CONTAINER — DECLARES_METHOD → gui.game_control.gc_constants.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.game_control.gc_constants.CONST_CONTAINER — DECLARES_METHOD → gui.game_control.gc_constants.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.game_control.gc_constants.CONST_CONTAINER — DECLARES_METHOD → gui.game_control.gc_constants.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.game_control.gc_constants.CONST_CONTAINER — DECLARES_METHOD → gui.game_control.gc_constants.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.game_control.gc_constants.CONST_CONTAINER — DECLARES_METHOD → gui.game_control.gc_constants.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.game_control.gc_constants.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.gc_constants.PROMO — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:47Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
