# gui.Scaleform.daapi.view.meta.SessionStatsPopoverMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.SessionStatsPopoverMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:39:55Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.SessionStatsPopoverMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "SessionStatsPopoverMeta", 
    "SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.SessionStatsPopoverMeta.SessionStatsPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "as_setDataS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.SessionStatsPopoverMeta.SessionStatsPopoverMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SessionStatsPopoverMeta.SessionStatsPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SessionStatsPopoverMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SessionStatsPopoverMeta.SmartPopOverView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.SessionStatsPopoverMeta.SessionStatsPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SessionStatsPopoverMeta.SessionStatsPopoverMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SessionStatsPopoverMeta.SessionStatsPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.SessionStatsPopoverMeta.SmartPopOverView — INHERITS → gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:39:55Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
