# gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView runtime API

- Module: gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:35Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AbstractRallyView", 
    "AbstractRallyViewMeta", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyView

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

### gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyView.setData

- Kind: method
- Signature: (self, initialData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyView"
}

### gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_getPyAliasS", 
    "as_loadBrowserS", 
    "as_setPyAliasS", 
    "viewSize"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta.as_getPyAliasS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta.as_loadBrowserS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta.as_setPyAliasS

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta.viewSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta.as_getPyAliasS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta.as_loadBrowserS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta.as_setPyAliasS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta.viewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyView.setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyView — INHERITS → gui.Scaleform.daapi.view.meta.AbstractRallyViewMeta.AbstractRallyViewMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:35Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
