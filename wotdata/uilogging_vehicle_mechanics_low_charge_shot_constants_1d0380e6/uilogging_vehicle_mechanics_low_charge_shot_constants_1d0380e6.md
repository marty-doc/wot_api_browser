# uilogging.vehicle_mechanics.low_charge_shot.constants runtime API

- Module: uilogging.vehicle_mechanics.low_charge_shot.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:04Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### uilogging.vehicle_mechanics.low_charge_shot.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "Enum", 
    "FEATURE_LOW_CHARGE_SHOT", 
    "LOW_CHARGE_SHOT_SCREEN", 
    "LowChargeShotItems", 
    "absolute_import"
  ]
}

### uilogging.vehicle_mechanics.low_charge_shot.constants.Enum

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

### uilogging.vehicle_mechanics.low_charge_shot.constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.vehicle_mechanics.low_charge_shot.constants.Enum", 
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

### uilogging.vehicle_mechanics.low_charge_shot.constants.FEATURE_LOW_CHARGE_SHOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.vehicle_mechanics.low_charge_shot.constants.LOW_CHARGE_SHOT_SCREEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.vehicle_mechanics.low_charge_shot.constants.LowChargeShotItems

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AIMING_CIRCLE", 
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

- uilogging.vehicle_mechanics.low_charge_shot.constants.Enum — DECLARES_METHOD → uilogging.vehicle_mechanics.low_charge_shot.constants.Enum._convert (Runtime class dictionary)
- uilogging.vehicle_mechanics.low_charge_shot.constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.vehicle_mechanics.low_charge_shot.constants.LowChargeShotItems — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.vehicle_mechanics.low_charge_shot.constants.LowChargeShotItems — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:04Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 4 relationships.
