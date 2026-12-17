# gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView runtime API

- Module: gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:32:44Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "SmartPopOverView", 
    "SmartPopOverViewMeta", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView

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

### gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "as_setPositionKeyPointS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverViewMeta.as_setPositionKeyPointS

- Kind: method
- Signature: (self, valX, valY)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverViewMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "valX", 
      "valY"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SmartPopOverViewMeta.py", 
    "first_line": 11, 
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

- gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverViewMeta.as_setPositionKeyPointS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverViewMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView — INHERITS → gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:32:44Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
