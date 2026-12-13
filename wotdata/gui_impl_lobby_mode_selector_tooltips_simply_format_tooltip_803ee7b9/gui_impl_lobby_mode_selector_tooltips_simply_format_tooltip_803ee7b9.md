# gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip runtime API

- Module: gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:24Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "R", 
    "SimpleTooltipContentModel", 
    "SimplyFormatTooltipView", 
    "ViewImpl", 
    "ViewSettings"
  ]
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getAlert", 
    "getBody", 
    "getHeader", 
    "getNote", 
    "setAlert", 
    "setBody", 
    "setHeader", 
    "setNote"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel.getAlert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel.getBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel.getHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel.getNote

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel.setAlert

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel.setBody

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel.setHeader

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel.setNote

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimplyFormatTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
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

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimplyFormatTooltipView._onLoading

- Kind: method
- Signature: (self, header, body)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimplyFormatTooltipView"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimplyFormatTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimplyFormatTooltipView"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl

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

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings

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

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings"
}

### gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel.getAlert (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel.getBody (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel.getHeader (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel.getNote (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel.setAlert (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel.setBody (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel.setHeader (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel.setNote (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimpleTooltipContentModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimplyFormatTooltipView — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimplyFormatTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimplyFormatTooltipView — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimplyFormatTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.SimplyFormatTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.mode_selector.tooltips.simply_format_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:00:41Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 37 relationships.
