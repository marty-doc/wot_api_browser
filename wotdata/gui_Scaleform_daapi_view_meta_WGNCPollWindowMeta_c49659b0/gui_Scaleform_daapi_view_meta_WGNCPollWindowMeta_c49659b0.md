# gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:12Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "WGNCPollWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setButtonLblS", 
    "as_setTextS", 
    "as_setWindowTitleS", 
    "onBtnClick", 
    "onLinkClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta.as_setButtonLblS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta"
}

### gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta.as_setTextS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta"
}

### gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta.as_setWindowTitleS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta"
}

### gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta.onBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta"
}

### gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta.onLinkClick

- Kind: method
- Signature: (self, actions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta.as_setButtonLblS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta.as_setTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta.as_setWindowTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta.onBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta.onLinkClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:12Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
