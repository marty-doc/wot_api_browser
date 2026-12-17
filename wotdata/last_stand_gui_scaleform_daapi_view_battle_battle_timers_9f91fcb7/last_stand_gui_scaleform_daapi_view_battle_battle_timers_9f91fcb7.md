# last_stand.gui.scaleform.daapi.view.battle.battle_timers runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.battle_timers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:38Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.battle_timers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BigWorld", 
    "COUNTDOWN_STATE", 
    "PreBattleTimer", 
    "R", 
    "_HIDE_ALL_DELAY", 
    "absolute_import", 
    "backport", 
    "battle_timers"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_timers.COUNTDOWN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "START", 
    "STOP", 
    "UNDEFINED", 
    "VISIBLE", 
    "WAIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_clearHideAllCB", 
    "_dispose", 
    "_doHideAll", 
    "_getMessage", 
    "_getWinConditionText", 
    "_getWinMessage", 
    "_onHideAll", 
    "updateBattleCtx"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._clearHideAllCB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/battle_timers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/battle_timers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._doHideAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/battle_timers.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/battle_timers.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._getWinConditionText

- Kind: method
- Signature: (self, battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/battle_timers.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._getWinMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/battle_timers.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._onHideAll

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "speed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/battle_timers.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer.updateBattleCtx

- Kind: method
- Signature: (self, battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/battle_timers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.battle_timers._HIDE_ALL_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.battle_timers.COUNTDOWN_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._clearHideAllCB (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._doHideAll (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._getMessage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._getWinConditionText (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._getWinMessage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._onHideAll (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer.updateBattleCtx (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer — INHERITS → gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers — IMPORTS → gui.Scaleform.daapi.view.battle.shared.battle_timers (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:38Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 13 relationships.
