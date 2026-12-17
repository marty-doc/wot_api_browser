# holiday_ops.ui_logging.logging_constants runtime API

- Module: holiday_ops.ui_logging.logging_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:48Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### holiday_ops.ui_logging.logging_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ENVIRONMENT_STATE_MAPPING", 
    "Enum", 
    "EnvironmentState", 
    "FEATURE", 
    "HOEnvironmentStates", 
    "HOLogActions", 
    "HOObjects", 
    "HOParentScreens", 
    "absolute_import"
  ]
}

### holiday_ops.ui_logging.logging_constants.Enum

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

### holiday_ops.ui_logging.logging_constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ui_logging.logging_constants.Enum", 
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

### holiday_ops.ui_logging.logging_constants.EnvironmentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "DAY", 
    "NIGHT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.ui_logging.logging_constants.FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.ui_logging.logging_constants.HOEnvironmentStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DAY", 
    "NIGHT", 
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

### holiday_ops.ui_logging.logging_constants.HOLogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CLICK", 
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

### holiday_ops.ui_logging.logging_constants.HOObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "TOWER", 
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

### holiday_ops.ui_logging.logging_constants.HOParentScreens

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "HANGAR", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.ui_logging.logging_constants.Enum — DECLARES_METHOD → holiday_ops.ui_logging.logging_constants.Enum._convert (Runtime class dictionary)
- holiday_ops.ui_logging.logging_constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.ui_logging.logging_constants.EnvironmentState — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.ui_logging.logging_constants.HOEnvironmentStates — INHERITS → __builtin__.str (Runtime class __bases__)
- holiday_ops.ui_logging.logging_constants.HOEnvironmentStates — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.ui_logging.logging_constants.HOLogActions — INHERITS → __builtin__.str (Runtime class __bases__)
- holiday_ops.ui_logging.logging_constants.HOLogActions — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.ui_logging.logging_constants.HOObjects — INHERITS → __builtin__.str (Runtime class __bases__)
- holiday_ops.ui_logging.logging_constants.HOObjects — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.ui_logging.logging_constants.HOParentScreens — INHERITS → __builtin__.str (Runtime class __bases__)
- holiday_ops.ui_logging.logging_constants.HOParentScreens — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:56:48Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 11 relationships.
