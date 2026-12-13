# messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta runtime API

- Module: messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:14Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "ChannelsManagementWindowMeta"
  ]
}

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.AbstractWindowView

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

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.AbstractWindowView"
}

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.AbstractWindowView"
}

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "as_freezSearchButtonS", 
    "as_getDataProviderS", 
    "as_hideChannelNameInputS", 
    "createChannel", 
    "getSearchLimitLabel", 
    "joinToChannel", 
    "searchToken"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.as_freezSearchButtonS

- Kind: method
- Signature: (self, isEnable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta"
}

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.as_getDataProviderS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta"
}

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.as_hideChannelNameInputS

- Kind: method
- Signature: (self, isHide)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta"
}

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.createChannel

- Kind: method
- Signature: (self, name, usePassword, password, retype)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta"
}

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.getSearchLimitLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta"
}

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.joinToChannel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta"
}

### messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.searchToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.AbstractWindowView — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.AbstractWindowView — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.as_freezSearchButtonS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.as_getDataProviderS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.as_hideChannelNameInputS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.createChannel (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.getSearchLimitLabel (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.joinToChannel (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta.searchToken (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:14Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
