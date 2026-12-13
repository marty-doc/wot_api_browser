# gui.Scaleform.daapi.view.meta.EULAMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.EULAMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:46Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.EULAMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "EULAMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.EULAMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.EULAMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EULAMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.EULAMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EULAMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_setEULATextS", 
    "onApply", 
    "onLinkClick", 
    "requestEULAText"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta.as_setEULATextS

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta"
}

### gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta.onApply

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta"
}

### gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta.onLinkClick

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta"
}

### gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta.requestEULAText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.EULAMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EULAMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EULAMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EULAMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EULAMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta.as_setEULATextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta.onApply (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta.onLinkClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta.requestEULAText (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EULAMeta.EULAMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:46Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
