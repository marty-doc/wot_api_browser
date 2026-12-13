# grinch.gui.impl.battle.grinch_help_view runtime API

- Module: grinch.gui.impl.battle.grinch_help_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:58Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### grinch.gui.impl.battle.grinch_help_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ArenaType", 
    "BigWorld", 
    "GrinchHelpView", 
    "GrinchHelpViewModel", 
    "GrinchHelpWindow", 
    "MapTypeEnum", 
    "R", 
    "TYPE_CHECKING", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "absolute_import"
  ]
}

### grinch.gui.impl.battle.grinch_help_view.GrinchHelpView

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

### grinch.gui.impl.battle.grinch_help_view.GrinchHelpView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.GrinchHelpView"
}

### grinch.gui.impl.battle.grinch_help_view.GrinchHelpView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.GrinchHelpView"
}

### grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getType", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel"
}

### grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel"
}

### grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel"
}

### grinch.gui.impl.battle.grinch_help_view.GrinchHelpWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### grinch.gui.impl.battle.grinch_help_view.MapTypeEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "GIFTDEFEND", 
    "LASTGIFTSTANDING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.battle.grinch_help_view.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### grinch.gui.impl.battle.grinch_help_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### grinch.gui.impl.battle.grinch_help_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewFlags"
}

### grinch.gui.impl.battle.grinch_help_view.ViewImpl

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

### grinch.gui.impl.battle.grinch_help_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

### grinch.gui.impl.battle.grinch_help_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

### grinch.gui.impl.battle.grinch_help_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

### grinch.gui.impl.battle.grinch_help_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

### grinch.gui.impl.battle.grinch_help_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

### grinch.gui.impl.battle.grinch_help_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

### grinch.gui.impl.battle.grinch_help_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

### grinch.gui.impl.battle.grinch_help_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

### grinch.gui.impl.battle.grinch_help_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

### grinch.gui.impl.battle.grinch_help_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

### grinch.gui.impl.battle.grinch_help_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

### grinch.gui.impl.battle.grinch_help_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

### grinch.gui.impl.battle.grinch_help_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

### grinch.gui.impl.battle.grinch_help_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

### grinch.gui.impl.battle.grinch_help_view.ViewSettings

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

### grinch.gui.impl.battle.grinch_help_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewSettings"
}

### grinch.gui.impl.battle.grinch_help_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewSettings"
}

### grinch.gui.impl.battle.grinch_help_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewSettings"
}

### grinch.gui.impl.battle.grinch_help_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewSettings"
}

### grinch.gui.impl.battle.grinch_help_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewSettings"
}

### grinch.gui.impl.battle.grinch_help_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewSettings"
}

### grinch.gui.impl.battle.grinch_help_view.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### grinch.gui.impl.battle.grinch_help_view.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### grinch.gui.impl.battle.grinch_help_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.WindowImpl"
}

### grinch.gui.impl.battle.grinch_help_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.WindowImpl"
}

### grinch.gui.impl.battle.grinch_help_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.WindowImpl"
}

### grinch.gui.impl.battle.grinch_help_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.WindowImpl"
}

### grinch.gui.impl.battle.grinch_help_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.WindowImpl"
}

### grinch.gui.impl.battle.grinch_help_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.WindowImpl"
}

### grinch.gui.impl.battle.grinch_help_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.WindowImpl"
}

### grinch.gui.impl.battle.grinch_help_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.WindowImpl"
}

### grinch.gui.impl.battle.grinch_help_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.WindowImpl"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel._initialize (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel.getType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel.setType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_help_view.GrinchHelpView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.GrinchHelpView._onLoading (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.GrinchHelpView — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_help_view.GrinchHelpView.viewModel (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_help_view.GrinchHelpView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_help_view.GrinchHelpWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_help_view.MapTypeEnum — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_help_view.ViewFlags — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.ViewFlags.getViewType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.ViewImpl._finalize (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.ViewImpl._onLoading (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.ViewImpl.createContextMenu (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.ViewImpl.createPopOver (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.ViewImpl.createToolTip (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_help_view.ViewSettings — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.ViewSettings.clear (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_help_view.ViewSettings.flags (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_help_view.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_help_view.ViewSettings.layoutID (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_help_view.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_help_view.ViewSettings.model (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_help_view.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_help_view.ViewSettings.proxy (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_help_view.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_help_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_help_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_help_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_help_view.WindowImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.WindowImpl._onClosed (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.WindowImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.WindowImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.WindowImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.WindowImpl._onMinimize (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.WindowImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.WindowImpl.cascade (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.WindowImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.WindowImpl.center (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.WindowImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_help_view.WindowImpl.move (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.WindowImpl — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_help_view.WindowImpl.area (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_help_view.WindowImpl — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_help_view.WindowImpl.windowModel (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_help_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_help_view — IMPORTS → ArenaType (Runtime module namespace reference)
- grinch.gui.impl.battle.grinch_help_view — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:58Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 48 relationships.
