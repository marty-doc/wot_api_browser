# gui.gift_system.constants runtime API

- Module: gui.gift_system.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:24Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.gift_system.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEV_STAMP_CODE", 
    "Enum", 
    "GiftMessageType", 
    "GifterResponseState", 
    "HubUpdateReason", 
    "IntEnum", 
    "unique"
  ]
}

### gui.gift_system.constants.DEV_STAMP_CODE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.gift_system.constants.Enum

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

### gui.gift_system.constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.constants.Enum", 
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

### gui.gift_system.constants.GiftMessageType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "HISTORY", 
    "INCOME", 
    "LIMITS", 
    "OUTCOME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.gift_system.constants.GifterResponseState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CENTER_DISCONNECTED", 
    "REQUESTS_DISABLED", 
    "REQUEST_IN_PROGRESS", 
    "WEB_FAILURE", 
    "WEB_SUCCESS", 
    "WGCG_NOT_AVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.gift_system.constants.HubUpdateReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "HISTORY", 
    "INCOME_GIFT", 
    "KEEPER_CLEAR", 
    "OUTCOME_GIFT", 
    "SETTINGS", 
    "STAMPER_UPDATE", 
    "WEB_STATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.gift_system.constants.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### gui.gift_system.constants.unique

- Kind: function
- Signature: (enumeration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enumeration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 825, 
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

- gui.gift_system.constants.Enum — DECLARES_METHOD → gui.gift_system.constants.Enum._convert (Runtime class dictionary)
- gui.gift_system.constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.gift_system.constants.GiftMessageType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.gift_system.constants.GifterResponseState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.gift_system.constants.HubUpdateReason — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.gift_system.constants.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- gui.gift_system.constants.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:24Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 7 relationships.
