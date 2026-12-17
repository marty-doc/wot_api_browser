# dog_tags_common.settings_constants runtime API

- Module: dog_tags_common.settings_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:09Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### dog_tags_common.settings_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DT_PDATA_KEY", 
    "Enum", 
    "SETTINGS_POSITIONS", 
    "Settings", 
    "absolute_import"
  ]
}

### dog_tags_common.settings_constants.DT_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dog_tags_common.settings_constants.Enum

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

### dog_tags_common.settings_constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.settings_constants.Enum", 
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

### dog_tags_common.settings_constants.Settings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "SHOW_DT_TO_KILLER", 
    "SHOW_VICTIMS_DT", 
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

- dog_tags_common.settings_constants.Enum — DECLARES_METHOD → dog_tags_common.settings_constants.Enum._convert (Runtime class dictionary)
- dog_tags_common.settings_constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- dog_tags_common.settings_constants.Settings — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:09Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 3 relationships.
