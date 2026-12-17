# comp7.gui.selectable_reward.constants runtime API

- Module: comp7.gui.selectable_reward.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:12Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### comp7.gui.selectable_reward.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Enum", 
    "Features", 
    "absolute_import"
  ]
}

### comp7.gui.selectable_reward.constants.Enum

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

### comp7.gui.selectable_reward.constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.constants.Enum", 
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

### comp7.gui.selectable_reward.constants.Features

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7", 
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

- comp7.gui.selectable_reward.constants.Enum — DECLARES_METHOD → comp7.gui.selectable_reward.constants.Enum._convert (Runtime class dictionary)
- comp7.gui.selectable_reward.constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.selectable_reward.constants.Features — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:12Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
