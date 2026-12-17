# gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip runtime API

- Module: gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:01Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IItemsCache", 
    "ITEM_TYPES", 
    "R", 
    "VehPostProgressionEntryPointTooltip", 
    "VehPostProgressionEntryPointTooltipModel", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency", 
    "filterIntCDsByItemType", 
    "typing"
  ]
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache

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

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache"
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache", 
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

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache", 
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

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache"
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache", 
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

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache", 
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

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache"
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ITEM_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_VehPostProgressionEntryPointTooltip__getStatus", 
    "_VehPostProgressionEntryPointTooltip__itemsCache", 
    "_VehPostProgressionEntryPointTooltip__parentScreen", 
    "_VehPostProgressionEntryPointTooltip__vehicle", 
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

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip._VehPostProgressionEntryPointTooltip__getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/veh_post_progression_entry_point_tooltip.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "parentScreen"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/veh_post_progression_entry_point_tooltip.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip"
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getHasVehiclesToUnlock", 
    "getHeader", 
    "getModulesExplored", 
    "getModulesTotal", 
    "getStatus", 
    "setDescription", 
    "setHasVehiclesToUnlock", 
    "setHeader", 
    "setModulesExplored", 
    "setModulesTotal", 
    "setStatus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/veh_post_progression_entry_point_tooltip_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/veh_post_progression_entry_point_tooltip_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getHasVehiclesToUnlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/veh_post_progression_entry_point_tooltip_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/veh_post_progression_entry_point_tooltip_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getModulesExplored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/veh_post_progression_entry_point_tooltip_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getModulesTotal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/veh_post_progression_entry_point_tooltip_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/veh_post_progression_entry_point_tooltip_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/veh_post_progression_entry_point_tooltip_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setHasVehiclesToUnlock

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/veh_post_progression_entry_point_tooltip_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setHeader

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/veh_post_progression_entry_point_tooltip_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setModulesExplored

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/veh_post_progression_entry_point_tooltip_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setModulesTotal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/veh_post_progression_entry_point_tooltip_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/veh_post_progression_entry_point_tooltip_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl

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

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl", 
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

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings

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

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings", 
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

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings"
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings"
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings"
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings"
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings"
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.filterIntCDsByItemType

- Kind: function
- Signature: (intCDs, itemTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "intCDs", 
      "itemTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 438, 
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

- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getHasVehiclesToUnlock (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getHeader (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getModulesExplored (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getModulesTotal (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getStatus (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setHasVehiclesToUnlock (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setHeader (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setModulesExplored (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setModulesTotal (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setStatus (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip._VehPostProgressionEntryPointTooltip__getStatus (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip — DECLARES_PROPERTY → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:01Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 53 relationships.
