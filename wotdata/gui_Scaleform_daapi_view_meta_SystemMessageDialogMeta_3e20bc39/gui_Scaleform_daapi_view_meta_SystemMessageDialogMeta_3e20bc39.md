# gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:06Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "SystemMessageDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setInitDataS", 
    "as_setMessageDataS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta.as_setInitDataS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta"
}

### gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta.as_setMessageDataS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta.as_setMessageDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:06Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
