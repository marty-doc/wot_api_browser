# gui.Scaleform.daapi.view.meta.SimpleWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.SimpleWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:03Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "SimpleWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setButtonsS", 
    "as_setImageS", 
    "as_setTextS", 
    "as_setWindowTitleS", 
    "onBtnClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setButtonsS

- Kind: method
- Signature: (self, buttonsList, align, btnWidth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta"
}

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setImageS

- Kind: method
- Signature: (self, imgPath, imgBottomMargin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta"
}

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setTextS

- Kind: method
- Signature: (self, header, descrition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta"
}

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setWindowTitleS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta"
}

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.onBtnClick

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setButtonsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setImageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setWindowTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.onBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:03Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
