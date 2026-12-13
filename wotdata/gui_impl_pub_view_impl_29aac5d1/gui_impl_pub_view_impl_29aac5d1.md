# gui.impl.pub.view_impl runtime API

- Module: gui.impl.pub.view_impl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:16Z
- Symbols: 219
- Resources: 0

## Runtime symbols

### gui.impl.pub.view_impl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "AdvancedToolTipWindow", 
    "ContextMenuContent", 
    "ContextMenuWindow", 
    "EventsHandler", 
    "IGuiLoader", 
    "PopOverViewImpl", 
    "PopOverWindow", 
    "R", 
    "SimpleToolTipWindow", 
    "SoftException", 
    "TViewModel", 
    "ToolTipWindow", 
    "View", 
    "ViewEvent", 
    "ViewImpl", 
    "ViewModel", 
    "Window", 
    "WindowLayer", 
    "WindowStatus", 
    "_BACKPORT_POPOVER_DIRECTION_OVERRIDE", 
    "_logger", 
    "absolute_import", 
    "createBackportContextMenuWindow", 
    "createParamTooltipWindow", 
    "createWulfTooltipWindow", 
    "dependency", 
    "json", 
    "logging", 
    "patched_typing", 
    "typing"
  ]
}

### gui.impl.pub.view_impl.AdvancedToolTipWindow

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

### gui.impl.pub.view_impl.ContextMenuContent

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

### gui.impl.pub.view_impl.ContextMenuContent._ContextMenuContent__onItemClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ContextMenuContent"
}

### gui.impl.pub.view_impl.ContextMenuContent._addItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ContextMenuContent"
}

### gui.impl.pub.view_impl.ContextMenuContent._addSeparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ContextMenuContent"
}

### gui.impl.pub.view_impl.ContextMenuContent._addSubItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ContextMenuContent"
}

### gui.impl.pub.view_impl.ContextMenuContent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ContextMenuContent"
}

### gui.impl.pub.view_impl.ContextMenuContent._initItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ContextMenuContent"
}

### gui.impl.pub.view_impl.ContextMenuContent._onAction

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ContextMenuContent"
}

### gui.impl.pub.view_impl.ContextMenuContent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ContextMenuContent"
}

### gui.impl.pub.view_impl.ContextMenuContent._updateItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ContextMenuContent"
}

### gui.impl.pub.view_impl.ContextMenuContent.isGameface

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.ContextMenuContent"
}

### gui.impl.pub.view_impl.ContextMenuContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.ContextMenuContent"
}

### gui.impl.pub.view_impl.ContextMenuWindow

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

### gui.impl.pub.view_impl.EventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.pub.view_impl.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.EventsHandler"
}

### gui.impl.pub.view_impl.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.EventsHandler"
}

### gui.impl.pub.view_impl.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.EventsHandler"
}

### gui.impl.pub.view_impl.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.EventsHandler"
}

### gui.impl.pub.view_impl.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.EventsHandler"
}

### gui.impl.pub.view_impl.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.EventsHandler"
}

### gui.impl.pub.view_impl.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.pub.view_impl.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.IGuiLoader"
}

### gui.impl.pub.view_impl.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.IGuiLoader"
}

### gui.impl.pub.view_impl.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.IGuiLoader"
}

### gui.impl.pub.view_impl.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.IGuiLoader"
}

### gui.impl.pub.view_impl.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.IGuiLoader"
}

### gui.impl.pub.view_impl.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.IGuiLoader"
}

### gui.impl.pub.view_impl.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.IGuiLoader"
}

### gui.impl.pub.view_impl.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.IGuiLoader"
}

### gui.impl.pub.view_impl.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.IGuiLoader"
}

### gui.impl.pub.view_impl.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.IGuiLoader"
}

### gui.impl.pub.view_impl.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.IGuiLoader"
}

### gui.impl.pub.view_impl.PopOverViewImpl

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

### gui.impl.pub.view_impl.PopOverViewImpl.isCloseBtnVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.PopOverViewImpl"
}

### gui.impl.pub.view_impl.PopOverWindow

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

### gui.impl.pub.view_impl.PopOverWindow.popOverModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.PopOverWindow"
}

### gui.impl.pub.view_impl.SimpleToolTipWindow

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

### gui.impl.pub.view_impl.SimpleToolTipWindow.makeString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.SimpleToolTipWindow"
}

### gui.impl.pub.view_impl.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.impl.pub.view_impl.ToolTipWindow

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

### gui.impl.pub.view_impl.ToolTipWindow._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ToolTipWindow"
}

### gui.impl.pub.view_impl.ToolTipWindow.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ToolTipWindow"
}

### gui.impl.pub.view_impl.View

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_View__args", 
    "_View__eventManager", 
    "_View__isFocused", 
    "_View__isShown", 
    "_View__kwargs", 
    "_View__showingStatus", 
    "_View__soundExtension", 
    "_View__viewModel", 
    "_View__viewStatus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_cFini", 
    "_cFocusChanged", 
    "_cInit", 
    "_cOnViewEventReceived", 
    "_cReady", 
    "_cShowingStatusChanged", 
    "_cViewStatusChanged", 
    "_finalize", 
    "_initialize", 
    "_onFocus", 
    "_onHidden", 
    "_onLoaded", 
    "_onLoading", 
    "_onReady", 
    "_onShown", 
    "_swapShowingStates", 
    "_swapStates", 
    "addChild", 
    "canBeClosed", 
    "checkViewFlags", 
    "createContextMenu", 
    "createPopOver", 
    "createToolTip", 
    "destroy", 
    "destroyWindow", 
    "getChild", 
    "getChildView", 
    "getParentView", 
    "getParentWindow", 
    "getViewModel", 
    "getWindow", 
    "hide", 
    "isFocused", 
    "layer", 
    "layoutID", 
    "load", 
    "onFocusChanged", 
    "onShowingStatusChanged", 
    "onStatusChanged", 
    "removeChild", 
    "setChildView", 
    "sharedLayoutID", 
    "show", 
    "showingStatus", 
    "soundManager", 
    "uniqueID", 
    "viewFlags", 
    "viewStatus"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.pub.view_impl.View._cFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View._cFocusChanged

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View._cInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View._cOnViewEventReceived

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View._cReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View._cShowingStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View._cViewStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View._swapStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.addChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.checkViewFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.destroyWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.getChild

- Kind: method
- Signature: (self, childId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.getChildView

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.getParentView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.isFocused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.removeChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.setChildView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.viewFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.viewStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.ViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ViewEvent__core", 
    "bbox", 
    "contentID", 
    "decoratorID", 
    "direction", 
    "eventType", 
    "getArgument", 
    "hasArgument", 
    "isOn", 
    "mouse", 
    "targetViewID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.pub.view_impl.ViewEvent.bbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.ViewEvent"
}

### gui.impl.pub.view_impl.ViewEvent.contentID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.ViewEvent"
}

### gui.impl.pub.view_impl.ViewEvent.decoratorID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.ViewEvent"
}

### gui.impl.pub.view_impl.ViewEvent.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.ViewEvent"
}

### gui.impl.pub.view_impl.ViewEvent.eventType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.ViewEvent"
}

### gui.impl.pub.view_impl.ViewEvent.getArgument

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewEvent"
}

### gui.impl.pub.view_impl.ViewEvent.hasArgument

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewEvent"
}

### gui.impl.pub.view_impl.ViewEvent.isOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.ViewEvent"
}

### gui.impl.pub.view_impl.ViewEvent.mouse

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.ViewEvent"
}

### gui.impl.pub.view_impl.ViewEvent.targetViewID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.ViewEvent"
}

### gui.impl.pub.view_impl.ViewImpl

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

### gui.impl.pub.view_impl.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

### gui.impl.pub.view_impl.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

### gui.impl.pub.view_impl.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

### gui.impl.pub.view_impl.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

### gui.impl.pub.view_impl.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

### gui.impl.pub.view_impl.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

### gui.impl.pub.view_impl.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

### gui.impl.pub.view_impl.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

### gui.impl.pub.view_impl.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

### gui.impl.pub.view_impl.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

### gui.impl.pub.view_impl.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

### gui.impl.pub.view_impl.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

### gui.impl.pub.view_impl.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

### gui.impl.pub.view_impl.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

### gui.impl.pub.view_impl.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.pub.view_impl.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

### gui.impl.pub.view_impl.Window

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "_Window__attachToContent", 
    "_Window__attachToDecorator", 
    "_Window__detachFromContent", 
    "_Window__detachFromDecorator", 
    "_Window__em", 
    "_Window__isFocused", 
    "_Window__isReady", 
    "_Window__isShown", 
    "_Window__onContentStatusChanged", 
    "_Window__onDecoratorStatusChanged", 
    "_Window__showingStatus", 
    "_Window__windowStatus", 
    "_cFini", 
    "_cFocusChanged", 
    "_cInit", 
    "_cPositionChanged", 
    "_cReady", 
    "_cResized", 
    "_cShowingStatusChanged", 
    "_cWindowStatusChanged", 
    "_finalize", 
    "_getDecoratorViewModel", 
    "_initialize", 
    "_onContentReady", 
    "_onContentReleased", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onFocus", 
    "_onHidden", 
    "_onReady", 
    "_onShown", 
    "_swapShowingStates", 
    "canBeClosed", 
    "checkWindowFlags", 
    "content", 
    "decorator", 
    "destroy", 
    "getName", 
    "globalPosition", 
    "hide", 
    "isFocused", 
    "isHidden", 
    "isModal", 
    "isReady", 
    "layer", 
    "load", 
    "modalityFlag", 
    "onFocusChanged", 
    "onPositionChanged", 
    "onReady", 
    "onShowingStatusChanged", 
    "onSizeChanged", 
    "onStatusChanged", 
    "parent", 
    "position", 
    "reload", 
    "resetLayer", 
    "setContent", 
    "setDecorator", 
    "setLayer", 
    "setParent", 
    "show", 
    "showingStatus", 
    "size", 
    "stateFlag", 
    "tryFocus", 
    "typeFlag", 
    "uniqueID", 
    "windowFlags", 
    "windowStatus"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### gui.impl.pub.view_impl.Window._Window__attachToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._Window__attachToDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._Window__detachFromContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._Window__detachFromDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._Window__onContentStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._Window__onDecoratorStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._cFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._cFocusChanged

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._cInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._cPositionChanged

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._cReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._cResized

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._cShowingStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._cWindowStatusChanged

- Kind: method
- Signature: (self, _, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._getDecoratorViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._onContentReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._onContentReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.checkWindowFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.decorator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.globalPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.hide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.isFocused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.isModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.modalityFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.resetLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.setContent

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.setDecorator

- Kind: method
- Signature: (self, decorator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.setLayer

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.setParent

- Kind: method
- Signature: (self, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.stateFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.tryFocus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.typeFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.windowFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.windowStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.pub.view_impl.WindowStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.pub.view_impl._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.pub.view_impl.createBackportContextMenuWindow

- Kind: function
- Signature: (event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.pub.view_impl.createParamTooltipWindow

- Kind: function
- Signature: (event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.pub.view_impl.createWulfTooltipWindow

- Kind: function
- Signature: (event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.pub.view_impl.AdvancedToolTipWindow — INHERITS → gui.impl.pub.tooltip_window.ToolTipWindow (Runtime class __bases__)
- gui.impl.pub.view_impl.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.view_impl.ContextMenuContent._ContextMenuContent__onItemClicked (Runtime class dictionary)
- gui.impl.pub.view_impl.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.view_impl.ContextMenuContent._addItem (Runtime class dictionary)
- gui.impl.pub.view_impl.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.view_impl.ContextMenuContent._addSeparator (Runtime class dictionary)
- gui.impl.pub.view_impl.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.view_impl.ContextMenuContent._addSubItem (Runtime class dictionary)
- gui.impl.pub.view_impl.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.view_impl.ContextMenuContent._finalize (Runtime class dictionary)
- gui.impl.pub.view_impl.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.view_impl.ContextMenuContent._initItems (Runtime class dictionary)
- gui.impl.pub.view_impl.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.view_impl.ContextMenuContent._onAction (Runtime class dictionary)
- gui.impl.pub.view_impl.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.view_impl.ContextMenuContent._onLoading (Runtime class dictionary)
- gui.impl.pub.view_impl.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.view_impl.ContextMenuContent._updateItem (Runtime class dictionary)
- gui.impl.pub.view_impl.ContextMenuContent — DECLARES_PROPERTY → gui.impl.pub.view_impl.ContextMenuContent.isGameface (Runtime property descriptor)
- gui.impl.pub.view_impl.ContextMenuContent — DECLARES_PROPERTY → gui.impl.pub.view_impl.ContextMenuContent.viewModel (Runtime property descriptor)
- gui.impl.pub.view_impl.ContextMenuContent — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub.view_impl.ContextMenuWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.view_impl.EventsHandler — DECLARES_METHOD → gui.impl.pub.view_impl.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.impl.pub.view_impl.EventsHandler — DECLARES_METHOD → gui.impl.pub.view_impl.EventsHandler._getEvents (Runtime class dictionary)
- gui.impl.pub.view_impl.EventsHandler — DECLARES_METHOD → gui.impl.pub.view_impl.EventsHandler._getListeners (Runtime class dictionary)
- gui.impl.pub.view_impl.EventsHandler — DECLARES_METHOD → gui.impl.pub.view_impl.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.impl.pub.view_impl.EventsHandler — DECLARES_METHOD → gui.impl.pub.view_impl.EventsHandler._subscribe (Runtime class dictionary)
- gui.impl.pub.view_impl.EventsHandler — DECLARES_METHOD → gui.impl.pub.view_impl.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.impl.pub.view_impl.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.pub.view_impl.IGuiLoader — DECLARES_METHOD → gui.impl.pub.view_impl.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.pub.view_impl.IGuiLoader — DECLARES_METHOD → gui.impl.pub.view_impl.IGuiLoader.init (Runtime class dictionary)
- gui.impl.pub.view_impl.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.view_impl.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.pub.view_impl.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.view_impl.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.pub.view_impl.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.view_impl.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.pub.view_impl.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.view_impl.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.pub.view_impl.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.view_impl.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.pub.view_impl.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.view_impl.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.pub.view_impl.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.view_impl.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.pub.view_impl.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.view_impl.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.pub.view_impl.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.view_impl.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.pub.view_impl.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.pub.view_impl.PopOverViewImpl — DECLARES_PROPERTY → gui.impl.pub.view_impl.PopOverViewImpl.isCloseBtnVisible (Runtime property descriptor)
- gui.impl.pub.view_impl.PopOverViewImpl — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.pub.view_impl.PopOverWindow — DECLARES_PROPERTY → gui.impl.pub.view_impl.PopOverWindow.popOverModel (Runtime property descriptor)
- gui.impl.pub.view_impl.PopOverWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.view_impl.SimpleToolTipWindow — DECLARES_METHOD → gui.impl.pub.view_impl.SimpleToolTipWindow.makeString (Runtime class dictionary)
- gui.impl.pub.view_impl.SimpleToolTipWindow — INHERITS → gui.impl.pub.tooltip_window.ToolTipWindow (Runtime class __bases__)
- gui.impl.pub.view_impl.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.impl.pub.view_impl.ToolTipWindow — DECLARES_METHOD → gui.impl.pub.view_impl.ToolTipWindow._onReady (Runtime class dictionary)
- gui.impl.pub.view_impl.ToolTipWindow — DECLARES_METHOD → gui.impl.pub.view_impl.ToolTipWindow.move (Runtime class dictionary)
- gui.impl.pub.view_impl.ToolTipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.view_impl.ViewEvent — DECLARES_METHOD → gui.impl.pub.view_impl.ViewEvent.getArgument (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewEvent — DECLARES_METHOD → gui.impl.pub.view_impl.ViewEvent.hasArgument (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewEvent — DECLARES_PROPERTY → gui.impl.pub.view_impl.ViewEvent.bbox (Runtime property descriptor)
- gui.impl.pub.view_impl.ViewEvent — DECLARES_PROPERTY → gui.impl.pub.view_impl.ViewEvent.contentID (Runtime property descriptor)
- gui.impl.pub.view_impl.ViewEvent — DECLARES_PROPERTY → gui.impl.pub.view_impl.ViewEvent.decoratorID (Runtime property descriptor)
- gui.impl.pub.view_impl.ViewEvent — DECLARES_PROPERTY → gui.impl.pub.view_impl.ViewEvent.direction (Runtime property descriptor)
- gui.impl.pub.view_impl.ViewEvent — DECLARES_PROPERTY → gui.impl.pub.view_impl.ViewEvent.eventType (Runtime property descriptor)
- gui.impl.pub.view_impl.ViewEvent — DECLARES_PROPERTY → gui.impl.pub.view_impl.ViewEvent.isOn (Runtime property descriptor)
- gui.impl.pub.view_impl.ViewEvent — DECLARES_PROPERTY → gui.impl.pub.view_impl.ViewEvent.mouse (Runtime property descriptor)
- gui.impl.pub.view_impl.ViewEvent — DECLARES_PROPERTY → gui.impl.pub.view_impl.ViewEvent.targetViewID (Runtime property descriptor)
- gui.impl.pub.view_impl.ViewEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.pub.view_impl.ViewImpl — DECLARES_METHOD → gui.impl.pub.view_impl.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl — DECLARES_METHOD → gui.impl.pub.view_impl.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl — DECLARES_METHOD → gui.impl.pub.view_impl.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl — DECLARES_METHOD → gui.impl.pub.view_impl.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl — DECLARES_METHOD → gui.impl.pub.view_impl.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl — DECLARES_METHOD → gui.impl.pub.view_impl.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl — DECLARES_METHOD → gui.impl.pub.view_impl.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl — DECLARES_METHOD → gui.impl.pub.view_impl.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl — DECLARES_METHOD → gui.impl.pub.view_impl.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl — DECLARES_METHOD → gui.impl.pub.view_impl.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl — DECLARES_METHOD → gui.impl.pub.view_impl.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl — DECLARES_METHOD → gui.impl.pub.view_impl.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl — DECLARES_METHOD → gui.impl.pub.view_impl.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl — DECLARES_METHOD → gui.impl.pub.view_impl.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub.view_impl.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.pub.view_impl.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._getArray (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._getBool (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._getMap (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._getReal (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._getResource (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._getString (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._getValue (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._getView (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._initialize (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._setArray (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._setBool (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._setMap (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._setReal (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._setResource (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._setString (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._setValue (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._setView (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel.commit (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel.hold (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel.rollback (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — DECLARES_METHOD → gui.impl.pub.view_impl.ViewModel.transaction (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View._cFini (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View._cFocusChanged (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View._cInit (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View._cOnViewEventReceived (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View._cReady (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View._cViewStatusChanged (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View._finalize (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View._initialize (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View._onFocus (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View._onHidden (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View._onLoaded (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View._onLoading (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View._onReady (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View._onShown (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View._swapShowingStates (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View._swapStates (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View.addChild (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View.canBeClosed (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View.checkViewFlags (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View.createContextMenu (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View.createPopOver (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View.createToolTip (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View.destroy (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View.destroyWindow (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View.getChild (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View.getChildView (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View.getParentView (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View.getParentWindow (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View.getViewModel (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View.getWindow (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View.hide (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View.load (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View.removeChild (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View.setChildView (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_METHOD → gui.impl.pub.view_impl.View.show (Runtime class dictionary)
- gui.impl.pub.view_impl.View — DECLARES_PROPERTY → gui.impl.pub.view_impl.View.isFocused (Runtime property descriptor)
- gui.impl.pub.view_impl.View — DECLARES_PROPERTY → gui.impl.pub.view_impl.View.layer (Runtime property descriptor)
- gui.impl.pub.view_impl.View — DECLARES_PROPERTY → gui.impl.pub.view_impl.View.layoutID (Runtime property descriptor)
- gui.impl.pub.view_impl.View — DECLARES_PROPERTY → gui.impl.pub.view_impl.View.sharedLayoutID (Runtime property descriptor)
- gui.impl.pub.view_impl.View — DECLARES_PROPERTY → gui.impl.pub.view_impl.View.showingStatus (Runtime property descriptor)
- gui.impl.pub.view_impl.View — DECLARES_PROPERTY → gui.impl.pub.view_impl.View.soundManager (Runtime property descriptor)
- gui.impl.pub.view_impl.View — DECLARES_PROPERTY → gui.impl.pub.view_impl.View.uniqueID (Runtime property descriptor)
- gui.impl.pub.view_impl.View — DECLARES_PROPERTY → gui.impl.pub.view_impl.View.viewFlags (Runtime property descriptor)
- gui.impl.pub.view_impl.View — DECLARES_PROPERTY → gui.impl.pub.view_impl.View.viewStatus (Runtime property descriptor)
- gui.impl.pub.view_impl.View — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.pub.view_impl.View — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.pub.view_impl.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.view_impl.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._Window__attachToContent (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._Window__attachToDecorator (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._Window__detachFromContent (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._Window__detachFromDecorator (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._Window__onContentStatusChanged (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._Window__onDecoratorStatusChanged (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._cFini (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._cFocusChanged (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._cInit (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._cPositionChanged (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._cReady (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._cResized (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._cWindowStatusChanged (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._finalize (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._getDecoratorViewModel (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._initialize (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._onContentReady (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._onContentReleased (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._onDecoratorReady (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._onDecoratorReleased (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._onFocus (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._onHidden (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._onReady (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._onShown (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window._swapShowingStates (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window.canBeClosed (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window.checkWindowFlags (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window.destroy (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window.getName (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window.hide (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window.isHidden (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window.isModal (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window.load (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window.reload (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window.resetLayer (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window.setContent (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window.setDecorator (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window.setLayer (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window.setParent (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window.show (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_METHOD → gui.impl.pub.view_impl.Window.tryFocus (Runtime class dictionary)
- gui.impl.pub.view_impl.Window — DECLARES_PROPERTY → gui.impl.pub.view_impl.Window.content (Runtime property descriptor)
- gui.impl.pub.view_impl.Window — DECLARES_PROPERTY → gui.impl.pub.view_impl.Window.decorator (Runtime property descriptor)
- gui.impl.pub.view_impl.Window — DECLARES_PROPERTY → gui.impl.pub.view_impl.Window.globalPosition (Runtime property descriptor)
- gui.impl.pub.view_impl.Window — DECLARES_PROPERTY → gui.impl.pub.view_impl.Window.isFocused (Runtime property descriptor)
- gui.impl.pub.view_impl.Window — DECLARES_PROPERTY → gui.impl.pub.view_impl.Window.isReady (Runtime property descriptor)
- gui.impl.pub.view_impl.Window — DECLARES_PROPERTY → gui.impl.pub.view_impl.Window.layer (Runtime property descriptor)
- gui.impl.pub.view_impl.Window — DECLARES_PROPERTY → gui.impl.pub.view_impl.Window.modalityFlag (Runtime property descriptor)
- gui.impl.pub.view_impl.Window — DECLARES_PROPERTY → gui.impl.pub.view_impl.Window.parent (Runtime property descriptor)
- gui.impl.pub.view_impl.Window — DECLARES_PROPERTY → gui.impl.pub.view_impl.Window.position (Runtime property descriptor)
- gui.impl.pub.view_impl.Window — DECLARES_PROPERTY → gui.impl.pub.view_impl.Window.showingStatus (Runtime property descriptor)
- gui.impl.pub.view_impl.Window — DECLARES_PROPERTY → gui.impl.pub.view_impl.Window.size (Runtime property descriptor)
- gui.impl.pub.view_impl.Window — DECLARES_PROPERTY → gui.impl.pub.view_impl.Window.stateFlag (Runtime property descriptor)
- gui.impl.pub.view_impl.Window — DECLARES_PROPERTY → gui.impl.pub.view_impl.Window.typeFlag (Runtime property descriptor)
- gui.impl.pub.view_impl.Window — DECLARES_PROPERTY → gui.impl.pub.view_impl.Window.uniqueID (Runtime property descriptor)
- gui.impl.pub.view_impl.Window — DECLARES_PROPERTY → gui.impl.pub.view_impl.Window.windowFlags (Runtime property descriptor)
- gui.impl.pub.view_impl.Window — DECLARES_PROPERTY → gui.impl.pub.view_impl.Window.windowStatus (Runtime property descriptor)
- gui.impl.pub.view_impl.Window — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.pub.view_impl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.pub.view_impl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.pub.view_impl — IMPORTS → json (Runtime module namespace reference)
- gui.impl.pub.view_impl — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.pub.view_impl — IMPORTS → py2to3.patched_typing (Runtime module namespace reference)
- gui.impl.pub.view_impl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:16Z | runtime_introspection | Read-only REPL inventory: 219 symbols and 223 relationships.
