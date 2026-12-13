# gui.Scaleform.daapi.view.meta.GoodieInfoMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.GoodieInfoMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:48Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.GoodieInfoMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "GoodieInfoMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.GoodieInfoMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.GoodieInfoMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.GoodieInfoMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.GoodieInfoMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.GoodieInfoMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setInfoS", 
    "onCancelClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta.as_setInfoS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta"
}

### gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta.onCancelClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.GoodieInfoMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.GoodieInfoMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.GoodieInfoMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.GoodieInfoMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.GoodieInfoMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta.as_setInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:48Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
