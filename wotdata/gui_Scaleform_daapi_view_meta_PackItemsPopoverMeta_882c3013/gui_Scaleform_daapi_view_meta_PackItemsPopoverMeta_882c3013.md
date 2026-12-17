# gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:39:05Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "PackItemsPopoverMeta", 
    "SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.PackItemsPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_setItemsS", 
    "showTooltip"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.PackItemsPopoverMeta.as_setItemsS

- Kind: method
- Signature: (self, title, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.PackItemsPopoverMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "title", 
      "items"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PackItemsPopoverMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.PackItemsPopoverMeta.showTooltip

- Kind: method
- Signature: (self, intCD, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.PackItemsPopoverMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "itemType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PackItemsPopoverMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.SmartPopOverView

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

- gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.PackItemsPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.PackItemsPopoverMeta.as_setItemsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.PackItemsPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.PackItemsPopoverMeta.showTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.PackItemsPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.PackItemsPopoverMeta.SmartPopOverView — INHERITS → gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:39:05Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
