# gui.battle_control.requests.settings runtime API

- Module: gui.battle_control.requests.settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:28Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.battle_control.requests.settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AVATAR_REQUEST_TYPE", 
    "CONST_CONTAINER", 
    "DEFAULT_COOLDOWN", 
    "absolute_import"
  ]
}

### gui.battle_control.requests.settings.AVATAR_REQUEST_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "SEND_INVITES"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.requests.settings.CONST_CONTAINER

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

### gui.battle_control.requests.settings.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.settings.CONST_CONTAINER"
}

### gui.battle_control.requests.settings.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.settings.CONST_CONTAINER"
}

### gui.battle_control.requests.settings.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.settings.CONST_CONTAINER"
}

### gui.battle_control.requests.settings.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.settings.CONST_CONTAINER"
}

### gui.battle_control.requests.settings.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.settings.CONST_CONTAINER"
}

### gui.battle_control.requests.settings.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.settings.CONST_CONTAINER"
}

### gui.battle_control.requests.settings.DEFAULT_COOLDOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.requests.settings.AVATAR_REQUEST_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.requests.settings.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.requests.settings.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.battle_control.requests.settings.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.requests.settings.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.battle_control.requests.settings.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.requests.settings.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.battle_control.requests.settings.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.requests.settings.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.battle_control.requests.settings.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.requests.settings.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.battle_control.requests.settings.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.requests.settings.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.battle_control.requests.settings.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:18Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 8 relationships.
