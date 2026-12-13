# gui.impl.lobby.common.tooltips.simple_icon_tooltip_view runtime API

- Module: gui.impl.lobby.common.tooltips.simple_icon_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:27Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "HeaderType", 
    "R", 
    "SimpleIconTooltipModel", 
    "SimpleIconTooltipView", 
    "ViewImpl", 
    "ViewSettings"
  ]
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.HeaderType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALERT", 
    "ATTENTION", 
    "BLOCKER", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getBody", 
    "getHeader", 
    "getHeaderType", 
    "getIcon", 
    "setBody", 
    "setHeader", 
    "setHeaderType", 
    "setIcon"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel.getBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel.getHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel.getHeaderType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel.setBody

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel.setHeader

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel.setHeaderType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_SimpleIconTooltipView__body", 
    "_SimpleIconTooltipView__header", 
    "_SimpleIconTooltipView__headerType", 
    "_SimpleIconTooltipView__icon", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipView"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipView"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl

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

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings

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

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings"
}

### gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.HeaderType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel.getBody (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel.getHeader (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel.getHeaderType (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel.setBody (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel.setHeader (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel.setHeaderType (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipView — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipView — DECLARES_PROPERTY → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.SimpleIconTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.common.tooltips.simple_icon_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:55:22Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 38 relationships.
