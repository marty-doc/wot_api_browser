# gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:41Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "ClanProfileMainWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.ClanProfileMainWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setDataS", 
    "as_setWindowTitleS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.ClanProfileMainWindowMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.ClanProfileMainWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.ClanProfileMainWindowMeta.as_setWindowTitleS

- Kind: method
- Signature: (self, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.ClanProfileMainWindowMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.ClanProfileMainWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.ClanProfileMainWindowMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.ClanProfileMainWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.ClanProfileMainWindowMeta.as_setWindowTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.ClanProfileMainWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:41Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
