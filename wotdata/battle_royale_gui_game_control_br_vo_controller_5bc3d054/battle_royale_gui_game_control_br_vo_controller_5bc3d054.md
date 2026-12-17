# battle_royale.gui.game_control.br_vo_controller runtime API

- Module: battle_royale.gui.game_control.br_vo_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:13Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### battle_royale.gui.game_control.br_vo_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BRVoiceOverController", 
    "BigWorld", 
    "CURRENT_REALM", 
    "IS_CHINA", 
    "WWISE", 
    "_RU_REALMS", 
    "_SWITCH_CHAR", 
    "_SWITCH_CHAR_FOR_NATIONS", 
    "_SWITCH_CN", 
    "_SWITCH_RU", 
    "_SWITCH_RU_OFF", 
    "_SWITCH_RU_ON", 
    "absolute_import", 
    "avatar_getter", 
    "isPlayerAvatar", 
    "nations", 
    "vehicles"
  ]
}

### battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BRVoiceOverController__compactDescrToSwitchValue", 
    "_BRVoiceOverController__isRuRealm", 
    "_BRVoiceOverController__onVehicleEnterWorld", 
    "_BRVoiceOverController__switchRuValue", 
    "_BRVoiceOverController__updateBattleSwitches", 
    "activate", 
    "deactivate", 
    "fini", 
    "init", 
    "onAvatarBecomePlayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController._BRVoiceOverController__compactDescrToSwitchValue

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/br_vo_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController._BRVoiceOverController__isRuRealm

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController"
}

### battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController._BRVoiceOverController__onVehicleEnterWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/br_vo_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController._BRVoiceOverController__switchRuValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController"
}

### battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController._BRVoiceOverController__updateBattleSwitches

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/br_vo_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/br_vo_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/br_vo_controller.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/br_vo_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/br_vo_controller.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/br_vo_controller.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.br_vo_controller.CURRENT_REALM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.game_control.br_vo_controller.IS_CHINA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_royale.gui.game_control.br_vo_controller._SWITCH_CHAR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.game_control.br_vo_controller._SWITCH_CN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.game_control.br_vo_controller._SWITCH_RU

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.game_control.br_vo_controller._SWITCH_RU_OFF

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.game_control.br_vo_controller._SWITCH_RU_ON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.game_control.br_vo_controller.isPlayerAvatar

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 41, 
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

- battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController — DECLARES_METHOD → battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController._BRVoiceOverController__compactDescrToSwitchValue (Runtime class dictionary)
- battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController — DECLARES_METHOD → battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController._BRVoiceOverController__onVehicleEnterWorld (Runtime class dictionary)
- battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController — DECLARES_METHOD → battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController._BRVoiceOverController__updateBattleSwitches (Runtime class dictionary)
- battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController — DECLARES_METHOD → battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController.activate (Runtime class dictionary)
- battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController — DECLARES_METHOD → battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController.deactivate (Runtime class dictionary)
- battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController — DECLARES_METHOD → battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController.fini (Runtime class dictionary)
- battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController — DECLARES_METHOD → battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController.init (Runtime class dictionary)
- battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController — DECLARES_METHOD → battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController.onAvatarBecomePlayer (Runtime class dictionary)
- battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController — DECLARES_PROPERTY → battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController._BRVoiceOverController__isRuRealm (Runtime property descriptor)
- battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController — DECLARES_PROPERTY → battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController._BRVoiceOverController__switchRuValue (Runtime property descriptor)
- battle_royale.gui.game_control.br_vo_controller.BRVoiceOverController — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.br_vo_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- battle_royale.gui.game_control.br_vo_controller — IMPORTS → WWISE (Runtime module namespace reference)
- battle_royale.gui.game_control.br_vo_controller — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- battle_royale.gui.game_control.br_vo_controller — IMPORTS → items.vehicles (Runtime module namespace reference)
- battle_royale.gui.game_control.br_vo_controller — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:13Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 16 relationships.
