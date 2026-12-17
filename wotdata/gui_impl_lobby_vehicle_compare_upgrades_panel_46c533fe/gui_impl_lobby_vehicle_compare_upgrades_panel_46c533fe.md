# gui.impl.lobby.vehicle_compare.upgrades_panel runtime API

- Module: gui.impl.lobby.vehicle_compare.upgrades_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:46Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### gui.impl.lobby.vehicle_compare.upgrades_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CompareUpgradesPanelView", 
    "CompareUpgradesPanelViewModel", 
    "IItemsCache", 
    "PostProgressionCompletion", 
    "R", 
    "UpgradesModel", 
    "UpgradesState", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "args2params", 
    "cmp_helpers", 
    "dependency", 
    "getFullProgressionState"
  ]
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_CompareUpgradesPanelView__createUpgradesModel", 
    "_CompareUpgradesPanelView__getSelectedState", 
    "_CompareUpgradesPanelView__hasPartialUpgrades", 
    "_CompareUpgradesPanelView__itemsCache", 
    "_CompareUpgradesPanelView__onSelectUpgrades", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._CompareUpgradesPanelView__createUpgradesModel

- Kind: method
- Signature: (state, isSelected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "state", 
      "isSelected"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/upgrades_panel.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._CompareUpgradesPanelView__getSelectedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/upgrades_panel.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._CompareUpgradesPanelView__hasPartialUpgrades

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/upgrades_panel.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._CompareUpgradesPanelView__onSelectUpgrades

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/upgrades_panel.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/upgrades_panel.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/upgrades_panel.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/upgrades_panel.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getUpgrades", 
    "getUpgradesType", 
    "onSelectUpgrades", 
    "setUpgrades"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_compare/compare_upgrades_panel_view_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel.getUpgrades

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_compare/compare_upgrades_panel_view_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel.getUpgradesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_compare/compare_upgrades_panel_view_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel.setUpgrades

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_compare/compare_upgrades_panel_view_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.PostProgressionCompletion

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EMPTY", 
    "FULL", 
    "PARTIAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getIsSelected", 
    "getState", 
    "setIsSelected", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_compare/upgrades_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel.getIsSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_compare/upgrades_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_compare/upgrades_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel.setIsSelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_compare/upgrades_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_compare/upgrades_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FULL_UPGRADES", 
    "PARTIAL_UPGRADES", 
    "ZERO_UPGRADES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.getFullProgressionState

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/veh_skill_tree/utils.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel.getUpgrades (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel.getUpgradesType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel.setUpgrades (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._CompareUpgradesPanelView__createUpgradesModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._CompareUpgradesPanelView__getSelectedState (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._CompareUpgradesPanelView__hasPartialUpgrades (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._CompareUpgradesPanelView__onSelectUpgrades (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._getEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView.update (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.upgrades_panel.PostProgressionCompletion — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel.getIsSelected (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel.getState (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel.setIsSelected (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel.setState (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewFlags — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.upgrades_panel — IMPORTS → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers (Runtime module namespace reference)
- gui.impl.lobby.vehicle_compare.upgrades_panel — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:46Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 59 relationships.
