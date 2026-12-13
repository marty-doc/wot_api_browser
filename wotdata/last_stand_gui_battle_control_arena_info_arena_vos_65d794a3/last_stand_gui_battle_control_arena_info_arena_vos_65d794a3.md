# last_stand.gui.battle_control.arena_info.arena_vos runtime API

- Module: last_stand.gui.battle_control.arena_info.arena_vos
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:56Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### last_stand.gui.battle_control.arena_info.arena_vos

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Enum", 
    "LSKeys", 
    "absolute_import"
  ]
}

### last_stand.gui.battle_control.arena_info.arena_vos.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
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

### last_stand.gui.battle_control.arena_info.arena_vos.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.arena_info.arena_vos.Enum"
}

### last_stand.gui.battle_control.arena_info.arena_vos.LSKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "VOIP_CONNECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.battle_control.arena_info.arena_vos.LSKeys.getKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.arena_info.arena_vos.LSKeys"
}

### last_stand.gui.battle_control.arena_info.arena_vos.LSKeys.getSortingKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.arena_info.arena_vos.LSKeys"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.battle_control.arena_info.arena_vos.Enum — DECLARES_METHOD → last_stand.gui.battle_control.arena_info.arena_vos.Enum._convert (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.arena_vos.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.arena_info.arena_vos.LSKeys — DECLARES_METHOD → last_stand.gui.battle_control.arena_info.arena_vos.LSKeys.getKeys (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.arena_vos.LSKeys — DECLARES_METHOD → last_stand.gui.battle_control.arena_info.arena_vos.LSKeys.getSortingKeys (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.arena_vos.LSKeys — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:56Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
