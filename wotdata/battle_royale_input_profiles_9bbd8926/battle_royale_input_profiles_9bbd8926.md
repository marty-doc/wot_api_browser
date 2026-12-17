# battle_royale.input_profiles runtime API

- Module: battle_royale.input_profiles
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:24Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### battle_royale.input_profiles

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "HAS_DEV_RESOURCES", 
    "Input", 
    "TriggerEvent", 
    "_devPredicate", 
    "_pausedAirdropLoot", 
    "_pausedDeathZones", 
    "_profile0", 
    "_spawnBot", 
    "absolute_import", 
    "finiBRInput", 
    "initBRInput", 
    "partial"
  ]
}

### battle_royale.input_profiles.HAS_DEV_RESOURCES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_royale.input_profiles.TriggerEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  Started

  Canceled

  Completed

  OnProcess

  Triggered

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Canceled", 
    "Completed", 
    "OnProcess", 
    "Started", 
    "Triggered", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### battle_royale.input_profiles.TriggerEvent.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.input_profiles.TriggerEvent"
}

### battle_royale.input_profiles._devPredicate

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/input_profiles.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.input_profiles._pausedAirdropLoot

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/input_profiles.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.input_profiles._pausedDeathZones

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/input_profiles.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.input_profiles._profile0

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.input_profiles._spawnBot

- Kind: function
- Signature: (botName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "botName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/input_profiles.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.input_profiles.finiBRInput

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/input_profiles.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.input_profiles.initBRInput

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/input_profiles.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.input_profiles.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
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

- battle_royale.input_profiles.TriggerEvent — DECLARES_PROPERTY → battle_royale.input_profiles.TriggerEvent.name (Runtime property descriptor)
- battle_royale.input_profiles.TriggerEvent — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- battle_royale.input_profiles.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.input_profiles — IMPORTS → BigWorld (Runtime module namespace reference)
- battle_royale.input_profiles — IMPORTS → Input (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:24Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 5 relationships.
