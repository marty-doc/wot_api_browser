# gui.Scaleform.daapi.view.meta.BoosterInfoMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.BoosterInfoMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:38Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.BoosterInfoMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "BoosterInfoMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.BoosterInfoMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.BoosterInfoMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BoosterInfoMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.BoosterInfoMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BoosterInfoMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.BoosterInfoMeta.BoosterInfoMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setBoosterInfoS", 
    "onCancelClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.BoosterInfoMeta.BoosterInfoMeta.as_setBoosterInfoS

- Kind: method
- Signature: (self, moduleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BoosterInfoMeta.BoosterInfoMeta"
}

### gui.Scaleform.daapi.view.meta.BoosterInfoMeta.BoosterInfoMeta.onCancelClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BoosterInfoMeta.BoosterInfoMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.BoosterInfoMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BoosterInfoMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BoosterInfoMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BoosterInfoMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BoosterInfoMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.BoosterInfoMeta.BoosterInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BoosterInfoMeta.BoosterInfoMeta.as_setBoosterInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BoosterInfoMeta.BoosterInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BoosterInfoMeta.BoosterInfoMeta.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BoosterInfoMeta.BoosterInfoMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:38Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
