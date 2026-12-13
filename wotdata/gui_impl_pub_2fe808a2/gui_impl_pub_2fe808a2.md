# gui.impl.pub runtime API

- Module: gui.impl.pub
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:14Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### gui.impl.pub

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "AdvancedToolTipWindow", 
    "ContextMenuContent", 
    "ContextMenuID", 
    "ContextMenuWindow", 
    "MainWindow", 
    "PopOverViewImpl", 
    "PopOverWindow", 
    "ServiceWindow", 
    "SimpleToolTipWindow", 
    "StandardWindow", 
    "ToolTipWindow", 
    "ViewImpl", 
    "WindowImpl", 
    "WindowView", 
    "absolute_import", 
    "context_menu_window", 
    "dialog_window", 
    "fullscreen_manager", 
    "gui_impl_constants", 
    "lobby_window", 
    "main_view", 
    "main_window", 
    "notification_commands", 
    "notification_window_controller", 
    "pop_over_window", 
    "pure_dialog_window", 
    "service_window", 
    "simple_dialog_window", 
    "standard_window", 
    "tooltip_window", 
    "view_component", 
    "view_impl", 
    "view_impl_helpers", 
    "window_impl", 
    "window_loader_controller", 
    "window_view"
  ]
}

### gui.impl.pub.AdvancedToolTipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.tooltip_window.ToolTipWindow"
  ]
}

### gui.impl.pub.ContextMenuContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_ContextMenuContent__onItemClicked", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addItem", 
    "_addSeparator", 
    "_addSubItem", 
    "_finalize", 
    "_initItems", 
    "_onAction", 
    "_onLoading", 
    "_updateItem", 
    "isGameface", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View"
  ]
}

### gui.impl.pub.ContextMenuContent._ContextMenuContent__onItemClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ContextMenuContent"
}

### gui.impl.pub.ContextMenuContent._addItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ContextMenuContent"
}

### gui.impl.pub.ContextMenuContent._addSeparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ContextMenuContent"
}

### gui.impl.pub.ContextMenuContent._addSubItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ContextMenuContent"
}

### gui.impl.pub.ContextMenuContent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ContextMenuContent"
}

### gui.impl.pub.ContextMenuContent._initItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ContextMenuContent"
}

### gui.impl.pub.ContextMenuContent._onAction

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ContextMenuContent"
}

### gui.impl.pub.ContextMenuContent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ContextMenuContent"
}

### gui.impl.pub.ContextMenuContent._updateItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ContextMenuContent"
}

### gui.impl.pub.ContextMenuContent.isGameface

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.ContextMenuContent"
}

### gui.impl.pub.ContextMenuContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.ContextMenuContent"
}

### gui.impl.pub.ContextMenuID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "EXAMPLE_ID"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.pub.ContextMenuWindow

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

### gui.impl.pub.MainWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.pub.MainWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.MainWindow"
}

### gui.impl.pub.MainWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.MainWindow"
}

### gui.impl.pub.PopOverViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "isCloseBtnVisible"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.pub.PopOverViewImpl.isCloseBtnVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.PopOverViewImpl"
}

### gui.impl.pub.PopOverWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "popOverModel"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.pub.PopOverWindow.popOverModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.PopOverWindow"
}

### gui.impl.pub.ServiceWindow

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

### gui.impl.pub.SimpleToolTipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SimpleToolTipWindow__gui", 
    "makeString"
  ], 
  "bases": [
    "gui.impl.pub.tooltip_window.ToolTipWindow"
  ]
}

### gui.impl.pub.SimpleToolTipWindow.makeString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.SimpleToolTipWindow"
}

### gui.impl.pub.StandardWindow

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

### gui.impl.pub.ToolTipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_onReady", 
    "_posX", 
    "_posY", 
    "move"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.pub.ToolTipWindow._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ToolTipWindow"
}

### gui.impl.pub.ToolTipWindow.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ToolTipWindow"
}

### gui.impl.pub.ViewImpl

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

### gui.impl.pub.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ViewImpl"
}

### gui.impl.pub.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ViewImpl"
}

### gui.impl.pub.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ViewImpl"
}

### gui.impl.pub.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ViewImpl"
}

### gui.impl.pub.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ViewImpl"
}

### gui.impl.pub.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ViewImpl"
}

### gui.impl.pub.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ViewImpl"
}

### gui.impl.pub.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ViewImpl"
}

### gui.impl.pub.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ViewImpl"
}

### gui.impl.pub.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ViewImpl"
}

### gui.impl.pub.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ViewImpl"
}

### gui.impl.pub.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ViewImpl"
}

### gui.impl.pub.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ViewImpl"
}

### gui.impl.pub.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.ViewImpl"
}

### gui.impl.pub.WindowImpl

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

### gui.impl.pub.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.WindowImpl"
}

### gui.impl.pub.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.WindowImpl"
}

### gui.impl.pub.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.WindowImpl"
}

### gui.impl.pub.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.WindowImpl"
}

### gui.impl.pub.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.WindowImpl"
}

### gui.impl.pub.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.WindowImpl"
}

### gui.impl.pub.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.WindowImpl"
}

### gui.impl.pub.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.WindowImpl"
}

### gui.impl.pub.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.WindowImpl"
}

### gui.impl.pub.WindowView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View"
  ]
}

### gui.impl.pub.WindowView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.WindowView"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.pub.AdvancedToolTipWindow — INHERITS → gui.impl.pub.tooltip_window.ToolTipWindow (Runtime class __bases__)
- gui.impl.pub.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.ContextMenuContent._ContextMenuContent__onItemClicked (Runtime class dictionary)
- gui.impl.pub.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.ContextMenuContent._addItem (Runtime class dictionary)
- gui.impl.pub.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.ContextMenuContent._addSeparator (Runtime class dictionary)
- gui.impl.pub.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.ContextMenuContent._addSubItem (Runtime class dictionary)
- gui.impl.pub.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.ContextMenuContent._finalize (Runtime class dictionary)
- gui.impl.pub.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.ContextMenuContent._initItems (Runtime class dictionary)
- gui.impl.pub.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.ContextMenuContent._onAction (Runtime class dictionary)
- gui.impl.pub.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.ContextMenuContent._onLoading (Runtime class dictionary)
- gui.impl.pub.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.ContextMenuContent._updateItem (Runtime class dictionary)
- gui.impl.pub.ContextMenuContent — DECLARES_PROPERTY → gui.impl.pub.ContextMenuContent.isGameface (Runtime property descriptor)
- gui.impl.pub.ContextMenuContent — DECLARES_PROPERTY → gui.impl.pub.ContextMenuContent.viewModel (Runtime property descriptor)
- gui.impl.pub.ContextMenuContent — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub.ContextMenuID — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.ContextMenuWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.MainWindow — DECLARES_METHOD → gui.impl.pub.MainWindow._finalize (Runtime class dictionary)
- gui.impl.pub.MainWindow — DECLARES_METHOD → gui.impl.pub.MainWindow._initialize (Runtime class dictionary)
- gui.impl.pub.MainWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.PopOverViewImpl — DECLARES_PROPERTY → gui.impl.pub.PopOverViewImpl.isCloseBtnVisible (Runtime property descriptor)
- gui.impl.pub.PopOverViewImpl — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.pub.PopOverWindow — DECLARES_PROPERTY → gui.impl.pub.PopOverWindow.popOverModel (Runtime property descriptor)
- gui.impl.pub.PopOverWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.ServiceWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.SimpleToolTipWindow — DECLARES_METHOD → gui.impl.pub.SimpleToolTipWindow.makeString (Runtime class dictionary)
- gui.impl.pub.SimpleToolTipWindow — INHERITS → gui.impl.pub.tooltip_window.ToolTipWindow (Runtime class __bases__)
- gui.impl.pub.StandardWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.ToolTipWindow — DECLARES_METHOD → gui.impl.pub.ToolTipWindow._onReady (Runtime class dictionary)
- gui.impl.pub.ToolTipWindow — DECLARES_METHOD → gui.impl.pub.ToolTipWindow.move (Runtime class dictionary)
- gui.impl.pub.ToolTipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.ViewImpl — DECLARES_METHOD → gui.impl.pub.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.pub.ViewImpl — DECLARES_METHOD → gui.impl.pub.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.pub.ViewImpl — DECLARES_METHOD → gui.impl.pub.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.pub.ViewImpl — DECLARES_METHOD → gui.impl.pub.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.pub.ViewImpl — DECLARES_METHOD → gui.impl.pub.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.pub.ViewImpl — DECLARES_METHOD → gui.impl.pub.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.pub.ViewImpl — DECLARES_METHOD → gui.impl.pub.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.pub.ViewImpl — DECLARES_METHOD → gui.impl.pub.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.pub.ViewImpl — DECLARES_METHOD → gui.impl.pub.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.pub.ViewImpl — DECLARES_METHOD → gui.impl.pub.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.pub.ViewImpl — DECLARES_METHOD → gui.impl.pub.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.pub.ViewImpl — DECLARES_METHOD → gui.impl.pub.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.pub.ViewImpl — DECLARES_METHOD → gui.impl.pub.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.pub.ViewImpl — DECLARES_METHOD → gui.impl.pub.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.pub.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.pub.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.pub.WindowImpl — DECLARES_METHOD → gui.impl.pub.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.pub.WindowImpl — DECLARES_METHOD → gui.impl.pub.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.pub.WindowImpl — DECLARES_METHOD → gui.impl.pub.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.pub.WindowImpl — DECLARES_METHOD → gui.impl.pub.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.pub.WindowImpl — DECLARES_METHOD → gui.impl.pub.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.pub.WindowImpl — DECLARES_METHOD → gui.impl.pub.WindowImpl.center (Runtime class dictionary)
- gui.impl.pub.WindowImpl — DECLARES_METHOD → gui.impl.pub.WindowImpl.move (Runtime class dictionary)
- gui.impl.pub.WindowImpl — DECLARES_PROPERTY → gui.impl.pub.WindowImpl.area (Runtime property descriptor)
- gui.impl.pub.WindowImpl — DECLARES_PROPERTY → gui.impl.pub.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.pub.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.pub.WindowView — DECLARES_PROPERTY → gui.impl.pub.WindowView.viewModel (Runtime property descriptor)
- gui.impl.pub.WindowView — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub — IMPORTS → gui.impl.pub.context_menu_window (Runtime module namespace reference)
- gui.impl.pub — IMPORTS → gui.impl.pub.dialog_window (Runtime module namespace reference)
- gui.impl.pub — IMPORTS → gui.impl.pub.fullscreen_manager (Runtime module namespace reference)
- gui.impl.pub — IMPORTS → gui.impl.pub.gui_impl_constants (Runtime module namespace reference)
- gui.impl.pub — IMPORTS → gui.impl.pub.lobby_window (Runtime module namespace reference)
- gui.impl.pub — IMPORTS → gui.impl.pub.main_view (Runtime module namespace reference)
- gui.impl.pub — IMPORTS → gui.impl.pub.main_window (Runtime module namespace reference)
- gui.impl.pub — IMPORTS → gui.impl.pub.notification_commands (Runtime module namespace reference)
- gui.impl.pub — IMPORTS → gui.impl.pub.notification_window_controller (Runtime module namespace reference)
- gui.impl.pub — IMPORTS → gui.impl.pub.pop_over_window (Runtime module namespace reference)
- gui.impl.pub — IMPORTS → gui.impl.pub.pure_dialog_window (Runtime module namespace reference)
- gui.impl.pub — IMPORTS → gui.impl.pub.service_window (Runtime module namespace reference)
- gui.impl.pub — IMPORTS → gui.impl.pub.simple_dialog_window (Runtime module namespace reference)
- gui.impl.pub — IMPORTS → gui.impl.pub.standard_window (Runtime module namespace reference)
- gui.impl.pub — IMPORTS → gui.impl.pub.tooltip_window (Runtime module namespace reference)
- gui.impl.pub — IMPORTS → gui.impl.pub.view_component (Runtime module namespace reference)
- gui.impl.pub — IMPORTS → gui.impl.pub.view_impl (Runtime module namespace reference)
- gui.impl.pub — IMPORTS → gui.impl.pub.view_impl_helpers (Runtime module namespace reference)
- gui.impl.pub — IMPORTS → gui.impl.pub.window_impl (Runtime module namespace reference)
- gui.impl.pub — IMPORTS → gui.impl.pub.window_loader_controller (Runtime module namespace reference)
- gui.impl.pub — IMPORTS → gui.impl.pub.window_view (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:14Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 79 relationships.
