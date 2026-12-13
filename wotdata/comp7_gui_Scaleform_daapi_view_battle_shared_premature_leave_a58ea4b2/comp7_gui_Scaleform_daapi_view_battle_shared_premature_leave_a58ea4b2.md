# comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave runtime API

- Module: comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:03Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "attribute_count": 7, 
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
  "attribute_count": 5, 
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
  "attribute_count": 8, 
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
  "callable": true
}

### comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.Scaleform.daapi.view.battle.shared.premature_leave.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-12T22:39:12Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 5 relationships.
