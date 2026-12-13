# uilogging.constants runtime API

- Module: uilogging.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:07Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### uilogging.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CommonLogActions", 
    "DEFAULT_LOGGER_NAME", 
    "Enum", 
    "InputLogActions", 
    "LogLevels", 
    "absolute_import"
  ]
}

### uilogging.constants.CommonLogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CLICK", 
    "KEYDOWN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.constants.DEFAULT_LOGGER_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.constants.Enum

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

### uilogging.constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.constants.Enum"
}

### uilogging.constants.InputLogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "TRIGGERED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.constants.LogLevels

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEBUG", 
    "INFO", 
    "NOTSET", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- uilogging.constants.CommonLogActions — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.constants.CommonLogActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.constants.Enum — DECLARES_METHOD → uilogging.constants.Enum._convert (Runtime class dictionary)
- uilogging.constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.constants.InputLogActions — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.constants.InputLogActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.constants.LogLevels — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:07Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 7 relationships.
