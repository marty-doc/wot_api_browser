# battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants runtime API

- Module: battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:20Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ConstInjector", 
    "QuestFlagTypes", 
    "absolute_import", 
    "flag_constants"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector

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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector._isEligible

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector.getExtraAttrs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.QuestFlagTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.QuestFlagTypes", 
    "constants_utils.ConstInjector"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector._isEligible (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector.inject (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.QuestFlagTypes — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.QuestFlagTypes — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.QuestFlagTypes (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants — IMPORTS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:20Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 7 relationships.
