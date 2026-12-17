# uilogging.limited_ui.constants runtime API

- Module: uilogging.limited_ui.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:59Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### uilogging.limited_ui.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Enum", 
    "FEATURE", 
    "LimitedUILogActions", 
    "LimitedUILogItem", 
    "LimitedUILogScreenParent", 
    "absolute_import"
  ]
}

### uilogging.limited_ui.constants.Enum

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

### uilogging.limited_ui.constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.limited_ui.constants.Enum", 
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

### uilogging.limited_ui.constants.FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.limited_ui.constants.LimitedUILogActions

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
    "enum.Enum"
  ]
}

### uilogging.limited_ui.constants.LimitedUILogItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DISABLE_LIMITED_UI_BUTTON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.limited_ui.constants.LimitedUILogScreenParent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "SETTINGS_WINDOW", 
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

- uilogging.limited_ui.constants.Enum — DECLARES_METHOD → uilogging.limited_ui.constants.Enum._convert (Runtime class dictionary)
- uilogging.limited_ui.constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.limited_ui.constants.LimitedUILogActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.limited_ui.constants.LimitedUILogItem — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.limited_ui.constants.LimitedUILogScreenParent — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:59Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 5 relationships.
