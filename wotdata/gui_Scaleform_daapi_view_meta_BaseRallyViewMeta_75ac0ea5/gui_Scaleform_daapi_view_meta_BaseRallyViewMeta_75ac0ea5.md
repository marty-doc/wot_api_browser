# gui.Scaleform.daapi.view.meta.BaseRallyViewMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.BaseRallyViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:35Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.BaseRallyViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractRallyView", 
    "BaseRallyViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.AbstractRallyView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "setData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.AbstractRallyViewMeta.AbstractRallyViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.AbstractRallyView.setData

- Kind: method
- Signature: (self, initialData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.AbstractRallyView"
}

### gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setCoolDownS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyView"
  ]
}

### gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta.as_setCoolDownS

- Kind: method
- Signature: (self, value, requestId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.AbstractRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.AbstractRallyView.setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.AbstractRallyView — INHERITS → gui.Scaleform.daapi.view.meta.AbstractRallyViewMeta.AbstractRallyViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta.as_setCoolDownS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:35Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
