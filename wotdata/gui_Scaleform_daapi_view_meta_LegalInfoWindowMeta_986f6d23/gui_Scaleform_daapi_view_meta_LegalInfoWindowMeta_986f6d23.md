# gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:49Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "LegalInfoWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setLegalInfoS", 
    "getLegalInfo", 
    "onCancelClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta.as_setLegalInfoS

- Kind: method
- Signature: (self, legalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta"
}

### gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta.getLegalInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta"
}

### gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta.onCancelClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta.as_setLegalInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta.getLegalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:49Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
