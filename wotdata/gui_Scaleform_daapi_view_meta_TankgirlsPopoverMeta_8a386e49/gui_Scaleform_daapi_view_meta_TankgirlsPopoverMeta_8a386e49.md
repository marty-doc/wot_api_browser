# gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:40:20Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "SmartPopOverView", 
    "TankgirlsPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.SmartPopOverView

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

### gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.TankgirlsPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_setListDataProviderS", 
    "onRecruitClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.TankgirlsPopoverMeta.as_setListDataProviderS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.TankgirlsPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TankgirlsPopoverMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.TankgirlsPopoverMeta.onRecruitClick

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.TankgirlsPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TankgirlsPopoverMeta.py", 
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

- gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.SmartPopOverView — INHERITS → gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.TankgirlsPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.TankgirlsPopoverMeta.as_setListDataProviderS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.TankgirlsPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.TankgirlsPopoverMeta.onRecruitClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankgirlsPopoverMeta.TankgirlsPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:40:20Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
