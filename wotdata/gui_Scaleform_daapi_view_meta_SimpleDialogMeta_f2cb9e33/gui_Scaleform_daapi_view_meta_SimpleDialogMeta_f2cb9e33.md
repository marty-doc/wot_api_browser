# gui.Scaleform.daapi.view.meta.SimpleDialogMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.SimpleDialogMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:02Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "SimpleDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "as_setButtonEnablingS", 
    "as_setButtonFocusS", 
    "as_setButtonsS", 
    "as_setTextS", 
    "as_setTitleS", 
    "onButtonClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setButtonEnablingS

- Kind: method
- Signature: (self, id, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta"
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setButtonFocusS

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta"
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setButtonsS

- Kind: method
- Signature: (self, buttonNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta"
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setTextS

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta"
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setTitleS

- Kind: method
- Signature: (self, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta"
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.onButtonClick

- Kind: method
- Signature: (self, buttonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setButtonEnablingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setButtonFocusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setButtonsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.onButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:02Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
