# gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:33Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractRallyWindowMeta", 
    "AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "as_enableWndCloseBtnS", 
    "as_loadViewS", 
    "canGoBack", 
    "onBrowseRallies", 
    "onCreateRally", 
    "onJoinRally"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.as_enableWndCloseBtnS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta"
}

### gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.as_loadViewS

- Kind: method
- Signature: (self, flashAlias, pyAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta"
}

### gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.canGoBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta"
}

### gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.onBrowseRallies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta"
}

### gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.onCreateRally

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta"
}

### gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.onJoinRally

- Kind: method
- Signature: (self, rallyId, slotIndex, peripheryId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta"
}

### gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractWindowView"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.as_enableWndCloseBtnS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.as_loadViewS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.canGoBack (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.onBrowseRallies (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.onCreateRally (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta.onJoinRally (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:33Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
