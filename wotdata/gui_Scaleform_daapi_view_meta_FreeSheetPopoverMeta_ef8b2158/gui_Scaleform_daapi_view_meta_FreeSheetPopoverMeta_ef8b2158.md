# gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:38:36Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FreeSheetPopoverMeta", 
    "SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setDataS", 
    "as_setListDataProviderS", 
    "onTaskClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FreeSheetPopoverMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta.as_setListDataProviderS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FreeSheetPopoverMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta.onTaskClick

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FreeSheetPopoverMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.SmartPopOverView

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

- gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta.as_setListDataProviderS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta.onTaskClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.SmartPopOverView — INHERITS → gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:38:36Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
