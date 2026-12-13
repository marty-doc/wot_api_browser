# comp7_light.gui.Scaleform.daapi.view.battle.shared.premature_leave runtime API

- Module: comp7_light.gui.Scaleform.daapi.view.battle.shared.premature_leave
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:41Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### comp7_light.gui.Scaleform.daapi.view.battle.shared.premature_leave

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AsyncReturn", 
    "DialogButtons", 
    "R", 
    "_DIMMER_ALPHA", 
    "absolute_import", 
    "showComp7LightLeaverAliveWindow", 
    "wg_async", 
    "wg_await"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.premature_leave.AsyncReturn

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

### comp7_light.gui.Scaleform.daapi.view.battle.shared.premature_leave.DialogButtons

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

### comp7_light.gui.Scaleform.daapi.view.battle.shared.premature_leave._DIMMER_ALPHA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.premature_leave.showComp7LightLeaverAliveWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.premature_leave.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.premature_leave.wg_await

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

- comp7_light.gui.Scaleform.daapi.view.battle.shared.premature_leave.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.premature_leave.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:50Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 2 relationships.
