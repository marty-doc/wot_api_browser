# gui.Scaleform.daapi.view.meta.RentalTermSelectionPopoverMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.RentalTermSelectionPopoverMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:39:45Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.RentalTermSelectionPopoverMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "RentalTermSelectionPopoverMeta", 
    "SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.RentalTermSelectionPopoverMeta.RentalTermSelectionPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_setInitDataS", 
    "selectTerm"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.RentalTermSelectionPopoverMeta.RentalTermSelectionPopoverMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.RentalTermSelectionPopoverMeta.RentalTermSelectionPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/RentalTermSelectionPopoverMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.RentalTermSelectionPopoverMeta.RentalTermSelectionPopoverMeta.selectTerm

- Kind: method
- Signature: (self, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.RentalTermSelectionPopoverMeta.RentalTermSelectionPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/RentalTermSelectionPopoverMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.RentalTermSelectionPopoverMeta.SmartPopOverView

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

- gui.Scaleform.daapi.view.meta.RentalTermSelectionPopoverMeta.RentalTermSelectionPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.RentalTermSelectionPopoverMeta.RentalTermSelectionPopoverMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.RentalTermSelectionPopoverMeta.RentalTermSelectionPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.RentalTermSelectionPopoverMeta.RentalTermSelectionPopoverMeta.selectTerm (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.RentalTermSelectionPopoverMeta.RentalTermSelectionPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.RentalTermSelectionPopoverMeta.SmartPopOverView — INHERITS → gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:39:45Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
