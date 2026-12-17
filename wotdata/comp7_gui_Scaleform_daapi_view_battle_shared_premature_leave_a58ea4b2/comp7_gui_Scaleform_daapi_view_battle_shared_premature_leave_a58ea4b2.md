# comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave runtime API

- Module: comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:01Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "AsyncReturn", 
    "BigWorld", 
    "DialogButtons", 
    "R", 
    "_DIMMER_ALPHA", 
    "absolute_import", 
    "showComp7LeaverAliveWindow", 
    "wg_async", 
    "wg_await"
  ]
}

### comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7", 
    "COMP7_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING_COMP7", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave.DialogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave._DIMMER_ALPHA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave.showComp7LeaverAliveWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave.ARENA_GUI_TYPE — INHERITS → constants.ARENA_GUI_TYPE (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave.ARENA_GUI_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:01Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 5 relationships.
