# uilogging.prebattle_highlights.constants runtime API

- Module: uilogging.prebattle_highlights.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:03Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### uilogging.prebattle_highlights.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "Enum", 
    "FEATURE", 
    "PrebattleHighlightsLogAction", 
    "PrebattleHighlightsLogKeys", 
    "absolute_import"
  ]
}

### uilogging.prebattle_highlights.constants.Enum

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

### uilogging.prebattle_highlights.constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.prebattle_highlights.constants.Enum", 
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

### uilogging.prebattle_highlights.constants.FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.prebattle_highlights.constants.PrebattleHighlightsLogAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COLLAPSE", 
    "VIEWED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.prebattle_highlights.constants.PrebattleHighlightsLogKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ESC", 
    "FULLY_VIEWED", 
    "NOT_ENOUGH_TIME", 
    "PBH", 
    "PBH_OUT_OF_FOCUS", 
    "SETTINGS_HISTORICAL", 
    "SETTINGS_PBH", 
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

- uilogging.prebattle_highlights.constants.Enum — DECLARES_METHOD → uilogging.prebattle_highlights.constants.Enum._convert (Runtime class dictionary)
- uilogging.prebattle_highlights.constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.prebattle_highlights.constants.PrebattleHighlightsLogAction — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.prebattle_highlights.constants.PrebattleHighlightsLogKeys — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:03Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 4 relationships.
