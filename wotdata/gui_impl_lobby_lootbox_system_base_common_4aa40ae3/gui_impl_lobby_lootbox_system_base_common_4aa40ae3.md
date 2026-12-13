# gui.impl.lobby.lootbox_system.base.common runtime API

- Module: gui.impl.lobby.lootbox_system.base.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:59:26Z
- Symbols: 172
- Resources: 0

## Runtime symbols

### gui.impl.lobby.lootbox_system.base.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "EventsHandler", 
    "MainViewImpl", 
    "PresentersMap", 
    "SubViewImpl", 
    "TYPE_CHECKING", 
    "View", 
    "ViewComponent", 
    "ViewEvent", 
    "Window", 
    "weakref"
  ]
}

### gui.impl.lobby.lootbox_system.base.common.EventsHandler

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

### gui.impl.lobby.lootbox_system.base.common.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.EventsHandler"
}

### gui.impl.lobby.lootbox_system.base.common.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.EventsHandler"
}

### gui.impl.lobby.lootbox_system.base.common.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.EventsHandler"
}

### gui.impl.lobby.lootbox_system.base.common.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.EventsHandler"
}

### gui.impl.lobby.lootbox_system.base.common.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.EventsHandler"
}

### gui.impl.lobby.lootbox_system.base.common.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.EventsHandler"
}

### gui.impl.lobby.lootbox_system.base.common.MainViewImpl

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
    "_getDefaultSubViewID", 
    "_getPresentersMap", 
    "switchToSubView"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.lootbox_system.base.common.MainViewImpl._getDefaultSubViewID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.MainViewImpl"
}

### gui.impl.lobby.lootbox_system.base.common.MainViewImpl._getPresentersMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.MainViewImpl"
}

### gui.impl.lobby.lootbox_system.base.common.MainViewImpl.switchToSubView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.MainViewImpl"
}

### gui.impl.lobby.lootbox_system.base.common.PresentersMap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_PresentersMap__tryToLoadPresenter", 
    "_makeLoadersMap", 
    "clear", 
    "get", 
    "itervalues"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.lootbox_system.base.common.PresentersMap._PresentersMap__tryToLoadPresenter

- Kind: method
- Signature: (self, subViewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.PresentersMap"
}

### gui.impl.lobby.lootbox_system.base.common.PresentersMap._makeLoadersMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.PresentersMap"
}

### gui.impl.lobby.lootbox_system.base.common.PresentersMap.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.PresentersMap"
}

### gui.impl.lobby.lootbox_system.base.common.PresentersMap.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.PresentersMap"
}

### gui.impl.lobby.lootbox_system.base.common.PresentersMap.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.PresentersMap"
}

### gui.impl.lobby.lootbox_system.base.common.SubViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "destroy", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.lobby.lootbox_system.base.common.SubViewImpl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.SubViewImpl"
}

### gui.impl.lobby.lootbox_system.base.common.SubViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.SubViewImpl"
}

### gui.impl.lobby.lootbox_system.base.common.SubViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.SubViewImpl"
}

### gui.impl.lobby.lootbox_system.base.common.SubViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.SubViewImpl"
}

### gui.impl.lobby.lootbox_system.base.common.SubViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.SubViewImpl"
}

### gui.impl.lobby.lootbox_system.base.common.SubViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.SubViewImpl"
}

### gui.impl.lobby.lootbox_system.base.common.SubViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.SubViewImpl"
}

### gui.impl.lobby.lootbox_system.base.common.SubViewImpl.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.SubViewImpl"
}

### gui.impl.lobby.lootbox_system.base.common.SubViewImpl.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.SubViewImpl"
}

### gui.impl.lobby.lootbox_system.base.common.SubViewImpl.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.SubViewImpl"
}

### gui.impl.lobby.lootbox_system.base.common.SubViewImpl.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.SubViewImpl"
}

### gui.impl.lobby.lootbox_system.base.common.SubViewImpl.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.SubViewImpl"
}

### gui.impl.lobby.lootbox_system.base.common.SubViewImpl.isLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.SubViewImpl"
}

### gui.impl.lobby.lootbox_system.base.common.SubViewImpl.parentView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.SubViewImpl"
}

### gui.impl.lobby.lootbox_system.base.common.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.lootbox_system.base.common.View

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

### gui.impl.lobby.lootbox_system.base.common.View._cFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View._cFocusChanged

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View._cInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View._cOnViewEventReceived

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View._cReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View._cShowingStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View._cViewStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View._swapStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.addChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.checkViewFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.destroyWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.getChild

- Kind: method
- Signature: (self, childId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.getChildView

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.getParentView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.isFocused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.removeChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.setChildView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.viewFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.View.viewStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.View"
}

### gui.impl.lobby.lootbox_system.base.common.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.lootbox_system.base.common.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewEvent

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

### gui.impl.lobby.lootbox_system.base.common.ViewEvent.bbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewEvent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewEvent.contentID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewEvent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewEvent.decoratorID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewEvent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewEvent.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewEvent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewEvent.eventType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewEvent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewEvent.getArgument

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewEvent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewEvent.hasArgument

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewEvent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewEvent.isOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewEvent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewEvent.mouse

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewEvent"
}

### gui.impl.lobby.lootbox_system.base.common.ViewEvent.targetViewID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.ViewEvent"
}

### gui.impl.lobby.lootbox_system.base.common.Window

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

### gui.impl.lobby.lootbox_system.base.common.Window._Window__attachToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._Window__attachToDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._Window__detachFromContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._Window__detachFromDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._Window__onContentStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._Window__onDecoratorStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._cFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._cFocusChanged

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._cInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._cPositionChanged

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._cReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._cResized

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._cShowingStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._cWindowStatusChanged

- Kind: method
- Signature: (self, _, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._getDecoratorViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._onContentReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._onContentReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.checkWindowFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.decorator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.globalPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.hide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.isFocused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.isModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.modalityFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.resetLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.setContent

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.setDecorator

- Kind: method
- Signature: (self, decorator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.setLayer

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.setParent

- Kind: method
- Signature: (self, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.stateFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.tryFocus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.typeFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.windowFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

### gui.impl.lobby.lootbox_system.base.common.Window.windowStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.common.Window"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.lootbox_system.base.common.EventsHandler — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.EventsHandler — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.EventsHandler._getEvents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.EventsHandler — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.EventsHandler._getListeners (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.EventsHandler — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.EventsHandler — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.EventsHandler._subscribe (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.EventsHandler — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.common.MainViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.MainViewImpl._getDefaultSubViewID (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.MainViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.MainViewImpl._getPresentersMap (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.MainViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.MainViewImpl.switchToSubView (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.MainViewImpl — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.common.PresentersMap — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.PresentersMap._PresentersMap__tryToLoadPresenter (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.PresentersMap — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.PresentersMap._makeLoadersMap (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.PresentersMap — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.PresentersMap.clear (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.PresentersMap — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.PresentersMap.get (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.PresentersMap — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.PresentersMap.itervalues (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.PresentersMap — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.common.SubViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.SubViewImpl.clear (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.SubViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.SubViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.SubViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.SubViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.SubViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.SubViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.SubViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.SubViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.SubViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.SubViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.SubViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.SubViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.SubViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.SubViewImpl.destroy (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.SubViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.SubViewImpl.finalize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.SubViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.SubViewImpl.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.SubViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.SubViewImpl.getViewModel (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.SubViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.SubViewImpl.initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.SubViewImpl — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.SubViewImpl.isLoaded (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.SubViewImpl — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.SubViewImpl.parentView (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.SubViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.common.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.common.ViewEvent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.ViewEvent.getArgument (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.ViewEvent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.ViewEvent.hasArgument (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.ViewEvent.bbox (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.ViewEvent.contentID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.ViewEvent.decoratorID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.ViewEvent.direction (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.ViewEvent.eventType (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.ViewEvent.isOn (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.ViewEvent.mouse (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.ViewEvent.targetViewID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.ViewEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View._cFini (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View._cFocusChanged (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View._cInit (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View._cOnViewEventReceived (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View._cReady (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View._cViewStatusChanged (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View._finalize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View._onFocus (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View._onHidden (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View._onLoaded (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View._onLoading (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View._onReady (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View._onShown (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View._swapShowingStates (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View._swapStates (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View.addChild (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View.canBeClosed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View.checkViewFlags (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View.createPopOver (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View.createToolTip (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View.destroy (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View.destroyWindow (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View.getChild (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View.getChildView (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View.getParentView (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View.getViewModel (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View.getWindow (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View.hide (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View.load (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View.removeChild (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View.setChildView (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.View.show (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.View.isFocused (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.View.layer (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.View.layoutID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.View.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.View.showingStatus (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.View.soundManager (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.View.uniqueID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.View.viewFlags (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.View — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.View.viewStatus (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.View — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.common.View — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._Window__attachToContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._Window__attachToDecorator (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._Window__detachFromContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._Window__detachFromDecorator (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._Window__onContentStatusChanged (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._Window__onDecoratorStatusChanged (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._cFini (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._cFocusChanged (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._cInit (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._cPositionChanged (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._cReady (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._cResized (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._cWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._finalize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._getDecoratorViewModel (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._onContentReady (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._onContentReleased (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._onFocus (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._onHidden (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._onReady (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._onShown (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window._swapShowingStates (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window.canBeClosed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window.checkWindowFlags (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window.destroy (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window.getName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window.hide (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window.isHidden (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window.isModal (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window.load (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window.reload (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window.resetLayer (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window.setContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window.setDecorator (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window.setLayer (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window.setParent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window.show (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.common.Window.tryFocus (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.Window.content (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.Window.decorator (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.Window.globalPosition (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.Window.isFocused (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.Window.isReady (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.Window.layer (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.Window.modalityFlag (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.Window.parent (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.Window.position (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.Window.showingStatus (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.Window.size (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.Window.stateFlag (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.Window.typeFlag (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.Window.uniqueID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.Window.windowFlags (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.Window — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.common.Window.windowStatus (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.common.Window — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.common — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:59:26Z | runtime_introspection | Read-only REPL inventory: 172 symbols and 172 relationships.
