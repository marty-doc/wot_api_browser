# gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:07Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "UseAwardSheetWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "accept", 
    "as_setDataS", 
    "as_setSettingsS", 
    "cancel"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta.accept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta"
}

### gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta.as_setDataS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta"
}

### gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta.as_setSettingsS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta"
}

### gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta.cancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta.accept (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta.as_setSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta.cancel (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:07Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
