# gui.Scaleform.daapi.view.meta.TrainingWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.TrainingWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:07Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.TrainingWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "TrainingWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setDataS", 
    "updateTrainingRoom"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta.as_setDataS

- Kind: method
- Signature: (self, info, mapsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta"
}

### gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta.updateTrainingRoom

- Kind: method
- Signature: (self, key, time, isPrivate, description)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta.updateTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:07Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
