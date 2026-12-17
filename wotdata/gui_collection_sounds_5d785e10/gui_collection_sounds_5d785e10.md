# gui.collection.sounds runtime API

- Module: gui.collection.sounds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:54Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.collection.sounds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "Enum", 
    "Sounds"
  ]
}

### gui.collection.sounds.Enum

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

### gui.collection.sounds.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.sounds.Enum", 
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

### gui.collection.sounds.Sounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "REWARD_SCREEN", 
    "STATE_PLACE", 
    "STATE_PLACE_GARAGE", 
    "STATE_PLACE_TASKS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.collection.sounds.Enum — DECLARES_METHOD → gui.collection.sounds.Enum._convert (Runtime class dictionary)
- gui.collection.sounds.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.collection.sounds.Sounds — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:54Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
