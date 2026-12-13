# messenger.gui.Scaleform.meta.ChannelWindowMeta runtime API

- Module: messenger.gui.Scaleform.meta.ChannelWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:14Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.meta.ChannelWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "ChannelWindowMeta"
  ]
}

### messenger.gui.Scaleform.meta.ChannelWindowMeta.AbstractWindowView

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

### messenger.gui.Scaleform.meta.ChannelWindowMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelWindowMeta.AbstractWindowView"
}

### messenger.gui.Scaleform.meta.ChannelWindowMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelWindowMeta.AbstractWindowView"
}

### messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setCloseEnabledS", 
    "as_setTitleS", 
    "showFAQWindow"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta.as_setCloseEnabledS

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta"
}

### messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta.as_setTitleS

- Kind: method
- Signature: (self, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta"
}

### messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta.showFAQWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.gui.Scaleform.meta.ChannelWindowMeta.AbstractWindowView — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelWindowMeta.AbstractWindowView — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelWindowMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta.as_setCloseEnabledS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta.as_setTitleS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta.showFAQWindow (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:14Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
