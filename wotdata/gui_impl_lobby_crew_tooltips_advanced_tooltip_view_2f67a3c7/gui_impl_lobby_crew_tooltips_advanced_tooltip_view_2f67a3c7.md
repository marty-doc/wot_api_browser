# gui.impl.lobby.crew.tooltips.advanced_tooltip_view runtime API

- Module: gui.impl.lobby.crew.tooltips.advanced_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:57:03Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AdvancedTooltipView", 
    "AdvancedTooltipViewModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings"
  ]
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_description", 
    "_header", 
    "_movie", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipView"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipView"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getHeader", 
    "getMovie", 
    "setDescription", 
    "setHeader", 
    "setMovie"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel.getHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel.getMovie

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel.setHeader

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel.setMovie

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel.getHeader (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel.getMovie (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel.setHeader (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel.setMovie (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipView — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipView — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.AdvancedTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.advanced_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:57:03Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 35 relationships.
