# gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:00Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "ReceivedInviteWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.ReceivedInviteWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "acceptInvite", 
    "as_setReceivedInviteInfoS", 
    "as_setTitleS", 
    "cancelInvite", 
    "declineInvite"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.ReceivedInviteWindowMeta.acceptInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.ReceivedInviteWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.ReceivedInviteWindowMeta.as_setReceivedInviteInfoS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.ReceivedInviteWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.ReceivedInviteWindowMeta.as_setTitleS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.ReceivedInviteWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.ReceivedInviteWindowMeta.cancelInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.ReceivedInviteWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.ReceivedInviteWindowMeta.declineInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.ReceivedInviteWindowMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.ReceivedInviteWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.ReceivedInviteWindowMeta.acceptInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.ReceivedInviteWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.ReceivedInviteWindowMeta.as_setReceivedInviteInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.ReceivedInviteWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.ReceivedInviteWindowMeta.as_setTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.ReceivedInviteWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.ReceivedInviteWindowMeta.cancelInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.ReceivedInviteWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.ReceivedInviteWindowMeta.declineInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ReceivedInviteWindowMeta.ReceivedInviteWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:00Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
