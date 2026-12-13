# gui.Scaleform.daapi.view.meta.ConfirmDialogMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.ConfirmDialogMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:42Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.ConfirmDialogMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "ConfirmDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.AbstractWindowView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_populate", 
    "onTryClosing"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setSettingsS", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta.as_setSettingsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta"
}

### gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta.submit

- Kind: method
- Signature: (self, selected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta.as_setSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:42Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
