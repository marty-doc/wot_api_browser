# gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers runtime API

- Module: gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:03Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AUTO_SHOOT_DEV_BURST_CLAMP", 
    "AUTO_SHOOT_DEV_KEYS", 
    "AutoShootDevCommand", 
    "Enum", 
    "absolute_import"
  ]
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.AUTO_SHOOT_DEV_BURST_CLAMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.AUTO_SHOOT_DEV_KEYS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.AutoShootDevCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CLAMP_BURST", 
    "RATE_DOWN", 
    "RATE_SPEED_DOWN", 
    "RATE_SPEED_UP", 
    "RATE_UP", 
    "RESET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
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

- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.AutoShootDevCommand — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.Enum — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.Enum._convert (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.Enum — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:03Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 3 relationships.
