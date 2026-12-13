# gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:48Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "FreeXPInfoWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.FreeXPInfoWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setSubmitLabelS", 
    "as_setTextS", 
    "as_setTitleS", 
    "onCancelButton", 
    "onSubmitButton"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.FreeXPInfoWindowMeta.as_setSubmitLabelS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.FreeXPInfoWindowMeta"
}

### gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.FreeXPInfoWindowMeta.as_setTextS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.FreeXPInfoWindowMeta"
}

### gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.FreeXPInfoWindowMeta.as_setTitleS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.FreeXPInfoWindowMeta"
}

### gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.FreeXPInfoWindowMeta.onCancelButton

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.FreeXPInfoWindowMeta"
}

### gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.FreeXPInfoWindowMeta.onSubmitButton

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.FreeXPInfoWindowMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.FreeXPInfoWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.FreeXPInfoWindowMeta.as_setSubmitLabelS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.FreeXPInfoWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.FreeXPInfoWindowMeta.as_setTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.FreeXPInfoWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.FreeXPInfoWindowMeta.as_setTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.FreeXPInfoWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.FreeXPInfoWindowMeta.onCancelButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.FreeXPInfoWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.FreeXPInfoWindowMeta.onSubmitButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FreeXPInfoWindowMeta.FreeXPInfoWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:48Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
