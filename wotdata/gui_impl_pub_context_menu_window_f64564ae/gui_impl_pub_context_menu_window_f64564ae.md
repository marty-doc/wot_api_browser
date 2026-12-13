# gui.impl.pub.context_menu_window runtime API

- Module: gui.impl.pub.context_menu_window
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:14Z
- Symbols: 117
- Resources: 0

## Runtime symbols

### gui.impl.pub.context_menu_window

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ContextMenuContent", 
    "ContextMenuContentModel", 
    "ContextMenuItemModel", 
    "ContextMenuSubItemModel", 
    "ContextMenuWindow", 
    "R", 
    "View", 
    "ViewFlags", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowView", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "typing"
  ]
}

### gui.impl.pub.context_menu_window.ContextMenuContent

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

### gui.impl.pub.context_menu_window.ContextMenuContent._ContextMenuContent__onItemClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContent"
}

### gui.impl.pub.context_menu_window.ContextMenuContent._addItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContent"
}

### gui.impl.pub.context_menu_window.ContextMenuContent._addSeparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContent"
}

### gui.impl.pub.context_menu_window.ContextMenuContent._addSubItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContent"
}

### gui.impl.pub.context_menu_window.ContextMenuContent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContent"
}

### gui.impl.pub.context_menu_window.ContextMenuContent._initItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContent"
}

### gui.impl.pub.context_menu_window.ContextMenuContent._onAction

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContent"
}

### gui.impl.pub.context_menu_window.ContextMenuContent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContent"
}

### gui.impl.pub.context_menu_window.ContextMenuContent._updateItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContent"
}

### gui.impl.pub.context_menu_window.ContextMenuContent.isGameface

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContent"
}

### gui.impl.pub.context_menu_window.ContextMenuContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContent"
}

### gui.impl.pub.context_menu_window.ContextMenuContentModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "contextMenuList", 
    "getContextMenuListType", 
    "getItemsCount", 
    "getSeparatorsCount", 
    "onItemClicked", 
    "setItemsCount", 
    "setSeparatorsCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.pub.context_menu_window.ContextMenuContentModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContentModel"
}

### gui.impl.pub.context_menu_window.ContextMenuContentModel.contextMenuList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContentModel"
}

### gui.impl.pub.context_menu_window.ContextMenuContentModel.getContextMenuListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContentModel"
}

### gui.impl.pub.context_menu_window.ContextMenuContentModel.getItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContentModel"
}

### gui.impl.pub.context_menu_window.ContextMenuContentModel.getSeparatorsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContentModel"
}

### gui.impl.pub.context_menu_window.ContextMenuContentModel.setItemsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContentModel"
}

### gui.impl.pub.context_menu_window.ContextMenuContentModel.setSeparatorsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContentModel"
}

### gui.impl.pub.context_menu_window.ContextMenuItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getId", 
    "getIsEnabled", 
    "getIsSeparator", 
    "getLabel", 
    "getSubItemsCount", 
    "getSubItemsListType", 
    "setIcon", 
    "setId", 
    "setIsEnabled", 
    "setIsSeparator", 
    "setLabel", 
    "setSubItemsCount", 
    "subItemsList"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.pub.context_menu_window.ContextMenuItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuItemModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuItemModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuItemModel.getIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuItemModel.getIsSeparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuItemModel.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuItemModel.getSubItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuItemModel.getSubItemsListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuItemModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuItemModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuItemModel.setIsEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuItemModel.setIsSeparator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuItemModel.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuItemModel.setSubItemsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuItemModel.subItemsList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuSubItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getId", 
    "getIsEnabled", 
    "getLabel", 
    "setIcon", 
    "setId", 
    "setIsEnabled", 
    "setLabel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.pub.context_menu_window.ContextMenuSubItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuSubItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuSubItemModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuSubItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuSubItemModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuSubItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuSubItemModel.getIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuSubItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuSubItemModel.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuSubItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuSubItemModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuSubItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuSubItemModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuSubItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuSubItemModel.setIsEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuSubItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuSubItemModel.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuSubItemModel"
}

### gui.impl.pub.context_menu_window.ContextMenuWindow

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

### gui.impl.pub.context_menu_window.View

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

### gui.impl.pub.context_menu_window.View._cFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._cFocusChanged

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._cInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._cOnViewEventReceived

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._cReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._cShowingStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._cViewStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._swapStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.addChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.checkViewFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.destroyWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.getChild

- Kind: method
- Signature: (self, childId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.getChildView

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.getParentView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.isFocused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.removeChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.setChildView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.viewFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.viewStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.ViewFlags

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

### gui.impl.pub.context_menu_window.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ViewFlags"
}

### gui.impl.pub.context_menu_window.ViewSettings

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

### gui.impl.pub.context_menu_window.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.ViewSettings"
}

### gui.impl.pub.context_menu_window.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.context_menu_window.ViewSettings"
}

### gui.impl.pub.context_menu_window.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.context_menu_window.ViewSettings"
}

### gui.impl.pub.context_menu_window.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.context_menu_window.ViewSettings"
}

### gui.impl.pub.context_menu_window.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.ViewSettings"
}

### gui.impl.pub.context_menu_window.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.context_menu_window.ViewSettings"
}

### gui.impl.pub.context_menu_window.WindowFlags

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

### gui.impl.pub.context_menu_window.WindowImpl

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

### gui.impl.pub.context_menu_window.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.WindowImpl"
}

### gui.impl.pub.context_menu_window.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.WindowImpl"
}

### gui.impl.pub.context_menu_window.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.WindowImpl"
}

### gui.impl.pub.context_menu_window.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.WindowImpl"
}

### gui.impl.pub.context_menu_window.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.WindowImpl"
}

### gui.impl.pub.context_menu_window.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.WindowImpl"
}

### gui.impl.pub.context_menu_window.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.WindowImpl"
}

### gui.impl.pub.context_menu_window.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.context_menu_window.WindowImpl"
}

### gui.impl.pub.context_menu_window.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.WindowImpl"
}

### gui.impl.pub.context_menu_window.WindowView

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

### gui.impl.pub.context_menu_window.WindowView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.WindowView"
}

### gui.impl.pub.context_menu_window._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.pub.context_menu_window.ContextMenuContentModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuContentModel._initialize (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContentModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuContentModel.getContextMenuListType (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContentModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuContentModel.getItemsCount (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContentModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuContentModel.getSeparatorsCount (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContentModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuContentModel.setItemsCount (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContentModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuContentModel.setSeparatorsCount (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContentModel — DECLARES_PROPERTY → gui.impl.pub.context_menu_window.ContextMenuContentModel.contextMenuList (Runtime property descriptor)
- gui.impl.pub.context_menu_window.ContextMenuContentModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.pub.context_menu_window.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuContent._ContextMenuContent__onItemClicked (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuContent._addItem (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuContent._addSeparator (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuContent._addSubItem (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuContent._finalize (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuContent._initItems (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuContent._onAction (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuContent._onLoading (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContent — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuContent._updateItem (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContent — DECLARES_PROPERTY → gui.impl.pub.context_menu_window.ContextMenuContent.isGameface (Runtime property descriptor)
- gui.impl.pub.context_menu_window.ContextMenuContent — DECLARES_PROPERTY → gui.impl.pub.context_menu_window.ContextMenuContent.viewModel (Runtime property descriptor)
- gui.impl.pub.context_menu_window.ContextMenuContent — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub.context_menu_window.ContextMenuItemModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuItemModel._initialize (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuItemModel.getIcon (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuItemModel.getId (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuItemModel.getIsEnabled (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuItemModel.getIsSeparator (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuItemModel.getLabel (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuItemModel.getSubItemsCount (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuItemModel.getSubItemsListType (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuItemModel.setIcon (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuItemModel.setId (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuItemModel.setIsEnabled (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuItemModel.setIsSeparator (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuItemModel.setLabel (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuItemModel.setSubItemsCount (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel — DECLARES_PROPERTY → gui.impl.pub.context_menu_window.ContextMenuItemModel.subItemsList (Runtime property descriptor)
- gui.impl.pub.context_menu_window.ContextMenuItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.pub.context_menu_window.ContextMenuSubItemModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuSubItemModel._initialize (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuSubItemModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuSubItemModel.getIcon (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuSubItemModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuSubItemModel.getId (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuSubItemModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuSubItemModel.getIsEnabled (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuSubItemModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuSubItemModel.getLabel (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuSubItemModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuSubItemModel.setIcon (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuSubItemModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuSubItemModel.setId (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuSubItemModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuSubItemModel.setIsEnabled (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuSubItemModel — DECLARES_METHOD → gui.impl.pub.context_menu_window.ContextMenuSubItemModel.setLabel (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuSubItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.pub.context_menu_window.ContextMenuWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.context_menu_window.ViewFlags — DECLARES_METHOD → gui.impl.pub.context_menu_window.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.context_menu_window.ViewSettings — DECLARES_METHOD → gui.impl.pub.context_menu_window.ViewSettings.clear (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.context_menu_window.ViewSettings.flags (Runtime property descriptor)
- gui.impl.pub.context_menu_window.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.context_menu_window.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.pub.context_menu_window.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.context_menu_window.ViewSettings.model (Runtime property descriptor)
- gui.impl.pub.context_menu_window.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.context_menu_window.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.pub.context_menu_window.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.context_menu_window.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.pub.context_menu_window.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View._cFini (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View._cFocusChanged (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View._cInit (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View._cOnViewEventReceived (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View._cReady (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View._cViewStatusChanged (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View._finalize (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View._initialize (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View._onFocus (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View._onHidden (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View._onLoaded (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View._onLoading (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View._onReady (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View._onShown (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View._swapShowingStates (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View._swapStates (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View.addChild (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View.canBeClosed (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View.checkViewFlags (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View.createContextMenu (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View.createPopOver (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View.createToolTip (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View.destroy (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View.destroyWindow (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View.getChild (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View.getChildView (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View.getParentView (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View.getParentWindow (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View.getViewModel (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View.getWindow (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View.hide (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View.load (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View.removeChild (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View.setChildView (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_METHOD → gui.impl.pub.context_menu_window.View.show (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View — DECLARES_PROPERTY → gui.impl.pub.context_menu_window.View.isFocused (Runtime property descriptor)
- gui.impl.pub.context_menu_window.View — DECLARES_PROPERTY → gui.impl.pub.context_menu_window.View.layer (Runtime property descriptor)
- gui.impl.pub.context_menu_window.View — DECLARES_PROPERTY → gui.impl.pub.context_menu_window.View.layoutID (Runtime property descriptor)
- gui.impl.pub.context_menu_window.View — DECLARES_PROPERTY → gui.impl.pub.context_menu_window.View.sharedLayoutID (Runtime property descriptor)
- gui.impl.pub.context_menu_window.View — DECLARES_PROPERTY → gui.impl.pub.context_menu_window.View.showingStatus (Runtime property descriptor)
- gui.impl.pub.context_menu_window.View — DECLARES_PROPERTY → gui.impl.pub.context_menu_window.View.soundManager (Runtime property descriptor)
- gui.impl.pub.context_menu_window.View — DECLARES_PROPERTY → gui.impl.pub.context_menu_window.View.uniqueID (Runtime property descriptor)
- gui.impl.pub.context_menu_window.View — DECLARES_PROPERTY → gui.impl.pub.context_menu_window.View.viewFlags (Runtime property descriptor)
- gui.impl.pub.context_menu_window.View — DECLARES_PROPERTY → gui.impl.pub.context_menu_window.View.viewStatus (Runtime property descriptor)
- gui.impl.pub.context_menu_window.View — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.pub.context_menu_window.View — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.pub.context_menu_window.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.context_menu_window.WindowImpl — DECLARES_METHOD → gui.impl.pub.context_menu_window.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.pub.context_menu_window.WindowImpl — DECLARES_METHOD → gui.impl.pub.context_menu_window.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.pub.context_menu_window.WindowImpl — DECLARES_METHOD → gui.impl.pub.context_menu_window.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.pub.context_menu_window.WindowImpl — DECLARES_METHOD → gui.impl.pub.context_menu_window.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.pub.context_menu_window.WindowImpl — DECLARES_METHOD → gui.impl.pub.context_menu_window.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.pub.context_menu_window.WindowImpl — DECLARES_METHOD → gui.impl.pub.context_menu_window.WindowImpl.center (Runtime class dictionary)
- gui.impl.pub.context_menu_window.WindowImpl — DECLARES_METHOD → gui.impl.pub.context_menu_window.WindowImpl.move (Runtime class dictionary)
- gui.impl.pub.context_menu_window.WindowImpl — DECLARES_PROPERTY → gui.impl.pub.context_menu_window.WindowImpl.area (Runtime property descriptor)
- gui.impl.pub.context_menu_window.WindowImpl — DECLARES_PROPERTY → gui.impl.pub.context_menu_window.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.pub.context_menu_window.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.pub.context_menu_window.WindowView — DECLARES_PROPERTY → gui.impl.pub.context_menu_window.WindowView.viewModel (Runtime property descriptor)
- gui.impl.pub.context_menu_window.WindowView — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub.context_menu_window — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.pub.context_menu_window — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.pub.context_menu_window — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:14Z | runtime_introspection | Read-only REPL inventory: 117 symbols and 119 relationships.
