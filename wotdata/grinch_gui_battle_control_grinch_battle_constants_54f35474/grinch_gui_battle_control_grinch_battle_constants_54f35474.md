# grinch.gui.battle_control.grinch_battle_constants runtime API

- Module: grinch.gui.battle_control.grinch_battle_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:07Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### grinch.gui.battle_control.grinch_battle_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ConstInjector", 
    "VEHICLE_VIEW_STATE", 
    "absolute_import", 
    "battle_constants"
  ]
}

### grinch.gui.battle_control.grinch_battle_constants.ConstInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_const_type", 
    "_extra_attrs", 
    "_isEligible", 
    "getExtraAttrs", 
    "inject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.battle_control.grinch_battle_constants.ConstInjector._isEligible

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.grinch_battle_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.grinch_battle_constants.ConstInjector.getExtraAttrs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.grinch_battle_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.grinch_battle_constants.ConstInjector.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.grinch_battle_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "personality"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.grinch_battle_constants.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BEING_CHASED_BY_MISSILE", 
    "DART_STUN", 
    "HEALING_INTERRUPTED", 
    "SONAR", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.VEHICLE_VIEW_STATE", 
    "constants_utils.ConstInjector"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.battle_control.grinch_battle_constants.ConstInjector — DECLARES_METHOD → grinch.gui.battle_control.grinch_battle_constants.ConstInjector._isEligible (Runtime class dictionary)
- grinch.gui.battle_control.grinch_battle_constants.ConstInjector — DECLARES_METHOD → grinch.gui.battle_control.grinch_battle_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- grinch.gui.battle_control.grinch_battle_constants.ConstInjector — DECLARES_METHOD → grinch.gui.battle_control.grinch_battle_constants.ConstInjector.inject (Runtime class dictionary)
- grinch.gui.battle_control.grinch_battle_constants.ConstInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.battle_control.grinch_battle_constants.VEHICLE_VIEW_STATE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.battle_control.grinch_battle_constants.VEHICLE_VIEW_STATE — INHERITS → gui.battle_control.battle_constants.VEHICLE_VIEW_STATE (Runtime class __bases__)
- grinch.gui.battle_control.grinch_battle_constants — IMPORTS → gui.battle_control.battle_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:07Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 7 relationships.
