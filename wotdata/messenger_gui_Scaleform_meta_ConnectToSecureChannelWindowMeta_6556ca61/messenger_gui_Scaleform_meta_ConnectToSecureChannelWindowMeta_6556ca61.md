# messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta runtime API

- Module: messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:14Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "ConnectToSecureChannelWindowMeta"
  ]
}

### messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.AbstractWindowView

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

### messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.AbstractWindowView"
}

### messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.AbstractWindowView"
}

### messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.ConnectToSecureChannelWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_infoMessageS", 
    "cancelPassword", 
    "sendPassword"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.ConnectToSecureChannelWindowMeta.as_infoMessageS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.ConnectToSecureChannelWindowMeta"
}

### messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.ConnectToSecureChannelWindowMeta.cancelPassword

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.ConnectToSecureChannelWindowMeta"
}

### messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.ConnectToSecureChannelWindowMeta.sendPassword

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.ConnectToSecureChannelWindowMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.AbstractWindowView — DECLARES_METHOD → messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.AbstractWindowView — DECLARES_METHOD → messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.ConnectToSecureChannelWindowMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.ConnectToSecureChannelWindowMeta.as_infoMessageS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.ConnectToSecureChannelWindowMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.ConnectToSecureChannelWindowMeta.cancelPassword (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.ConnectToSecureChannelWindowMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.ConnectToSecureChannelWindowMeta.sendPassword (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ConnectToSecureChannelWindowMeta.ConnectToSecureChannelWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:14Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
