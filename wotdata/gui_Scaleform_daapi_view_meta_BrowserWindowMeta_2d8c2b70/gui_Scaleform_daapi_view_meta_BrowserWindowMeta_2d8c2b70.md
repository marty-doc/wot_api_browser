# gui.Scaleform.daapi.view.meta.BrowserWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.BrowserWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:39Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.BrowserWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "BrowserWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.BrowserWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.BrowserWindowMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BrowserWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.BrowserWindowMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BrowserWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.BrowserWindowMeta.BrowserWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_configureS", 
    "as_setSizeS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.BrowserWindowMeta.BrowserWindowMeta.as_configureS

- Kind: method
- Signature: (self, title, showActionBtn, showCloseBtn, isSolidBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BrowserWindowMeta.BrowserWindowMeta"
}

### gui.Scaleform.daapi.view.meta.BrowserWindowMeta.BrowserWindowMeta.as_setSizeS

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BrowserWindowMeta.BrowserWindowMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.BrowserWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BrowserWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BrowserWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BrowserWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BrowserWindowMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.BrowserWindowMeta.BrowserWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BrowserWindowMeta.BrowserWindowMeta.as_configureS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BrowserWindowMeta.BrowserWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BrowserWindowMeta.BrowserWindowMeta.as_setSizeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BrowserWindowMeta.BrowserWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:39Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
