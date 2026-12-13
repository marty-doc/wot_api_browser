# gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:50Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "LoginQueueWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "as_setCancelLabelS", 
    "as_setMessageS", 
    "as_setTitleS", 
    "as_showAutoLoginBtnS", 
    "onAutoLoginClick", 
    "onCancelClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.as_setCancelLabelS

- Kind: method
- Signature: (self, cancelLabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta"
}

### gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.as_setMessageS

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta"
}

### gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.as_setTitleS

- Kind: method
- Signature: (self, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta"
}

### gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.as_showAutoLoginBtnS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta"
}

### gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.onAutoLoginClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta"
}

### gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.onCancelClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.as_setCancelLabelS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.as_setMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.as_setTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.as_showAutoLoginBtnS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.onAutoLoginClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:50Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
