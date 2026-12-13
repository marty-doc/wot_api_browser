# gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:42Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "ConfirmItemWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setDataS", 
    "as_setSettingsS", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta.as_setDataS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta.as_setSettingsS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta.submit

- Kind: method
- Signature: (self, count, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta.as_setSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:42Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
