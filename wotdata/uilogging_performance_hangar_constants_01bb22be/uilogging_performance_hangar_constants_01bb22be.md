# uilogging.performance.hangar.constants runtime API

- Module: uilogging.performance.hangar.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:01Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### uilogging.performance.hangar.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "Enum", 
    "Features", 
    "Groups", 
    "LogActions", 
    "absolute_import"
  ]
}

### uilogging.performance.hangar.constants.Enum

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

### uilogging.performance.hangar.constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.hangar.constants.Enum", 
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

### uilogging.performance.hangar.constants.Features

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "METRICS", 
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

### uilogging.performance.hangar.constants.Groups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "SPACE", 
    "VIEWS", 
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

### uilogging.performance.hangar.constants.LogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "SPACE_DISPOSED", 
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

- uilogging.performance.hangar.constants.Enum — DECLARES_METHOD → uilogging.performance.hangar.constants.Enum._convert (Runtime class dictionary)
- uilogging.performance.hangar.constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.performance.hangar.constants.Features — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.performance.hangar.constants.Features — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.performance.hangar.constants.Groups — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.performance.hangar.constants.Groups — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.performance.hangar.constants.LogActions — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.performance.hangar.constants.LogActions — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:01Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 8 relationships.
