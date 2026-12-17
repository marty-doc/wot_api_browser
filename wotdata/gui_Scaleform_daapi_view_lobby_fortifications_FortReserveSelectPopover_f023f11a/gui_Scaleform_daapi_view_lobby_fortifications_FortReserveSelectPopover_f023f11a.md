# gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover runtime API

- Module: gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:31:22Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ARTILLERY_STRIKE", 
    "CSReserveSelectEvent", 
    "FITTING_TYPES", 
    "FittingSelectPopoverMeta", 
    "FortReserveSelectPopover", 
    "IItemsCache", 
    "INSPIRATION", 
    "IUnitListener", 
    "R", 
    "RESERVE_PARAMS_LIST", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "formatters", 
    "logging", 
    "params_helper", 
    "text_styles", 
    "vo_converters"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.ARTILLERY_STRIKE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.CSReserveSelectEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "RESERVE_SELECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FITTING_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "ARTEFACT_SLOTS", 
    "BATTLE_ABILITY", 
    "BOOSTER", 
    "CHASSIS_FITTING_ITEM_RENDERER", 
    "CREW_BOOKS", 
    "CUSTOMIZATION", 
    "ENGINE_FITTING_BIG_ITEM_RENDERER", 
    "ENGINE_FITTING_ITEM_RENDERER", 
    "EQUIPMENT", 
    "FITTING_RENDERERS", 
    "GUN_TURRET_FITTING_ITEM_RENDERER", 
    "HANGAR_POPOVER_TOP_MARGIN", 
    "ITEM_TARGETS", 
    "LARGE_POPOVER_WIDTH", 
    "MANDATORY_SLOTS", 
    "MANDATORY_SLOTS_OVERRIDES", 
    "MEDUIM_POPOVER_WIDTH", 
    "MODULE", 
    "MODULE_FITTING_RENDERER_DATA_CLASS_NAME", 
    "OPTIONAL_DEVICE", 
    "ORDER", 
    "RADIO_FITTING_ITEM_RENDERER", 
    "RESERVES_SLOTS", 
    "RESERVE_FITTING_ITEM_RENDERER", 
    "RESERVE_PARAMS_ITEM_RENDERER", 
    "RESERVE_POPOVER_WIDTH", 
    "RESERVE_SLOT1", 
    "RESERVE_SLOT2", 
    "RESERVE_SLOT3", 
    "SHELL", 
    "SHORT_POPOVER_WIDTH", 
    "STORE_SLOTS", 
    "TARGET_HANGAR", 
    "TARGET_HANGAR_CANT_INSTALL", 
    "TARGET_HANGAR_DUPLICATE", 
    "TARGET_OTHER", 
    "TARGET_VEHICLE", 
    "VEHICLE", 
    "VEHICLE_CHASSIS", 
    "VEHICLE_CHASSIS_OVERRIDE", 
    "VEHICLE_DUAL_GUN", 
    "VEHICLE_ENGINE", 
    "VEHICLE_GUN", 
    "VEHICLE_GUN_OVERRIDE", 
    "VEHICLE_RADIO", 
    "VEHICLE_TURRET", 
    "VEHICLE_WHEELED_CHASSIS", 
    "VEHPREVIEW_POPOVER_MIN_AVAILABLE_HEIGHT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "as_updateS", 
    "buyVehicleModule", 
    "listOverlayClosed", 
    "onManageBattleAbilitiesClicked", 
    "setAutoRearm", 
    "setCurrentTab", 
    "setVehicleModule", 
    "showModuleInfo", 
    "upgradeVehicleModule"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.as_updateS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FittingSelectPopoverMeta.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.buyVehicleModule

- Kind: method
- Signature: (self, moduleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "moduleId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FittingSelectPopoverMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.listOverlayClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FittingSelectPopoverMeta.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.onManageBattleAbilitiesClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FittingSelectPopoverMeta.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.setAutoRearm

- Kind: method
- Signature: (self, autoRearm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "autoRearm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FittingSelectPopoverMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.setCurrentTab

- Kind: method
- Signature: (self, tabIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FittingSelectPopoverMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.setVehicleModule

- Kind: method
- Signature: (self, newId, oldId, isRemove)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "newId", 
      "oldId", 
      "isRemove"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FittingSelectPopoverMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.showModuleInfo

- Kind: method
- Signature: (self, moduleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "moduleId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FittingSelectPopoverMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.upgradeVehicleModule

- Kind: method
- Signature: (self, moduleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "moduleId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FittingSelectPopoverMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_FortReserveSelectPopover__buildList", 
    "_FortReserveSelectPopover__buildModuleData", 
    "_FortReserveSelectPopover__buildReserveParams", 
    "_FortReserveSelectPopover__getReserveGroup", 
    "_FortReserveSelectPopover__itemsCache", 
    "_populate", 
    "setCurrentTab", 
    "setVehicleModule"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover._FortReserveSelectPopover__buildList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/FortReserveSelectPopover.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover._FortReserveSelectPopover__buildModuleData

- Kind: method
- Signature: (self, selectedIdxs, reserve, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "selectedIdxs", 
      "reserve", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/FortReserveSelectPopover.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover._FortReserveSelectPopover__buildReserveParams

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/FortReserveSelectPopover.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover._FortReserveSelectPopover__getReserveGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/FortReserveSelectPopover.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/FortReserveSelectPopover.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover.setCurrentTab

- Kind: method
- Signature: (self, tabIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/FortReserveSelectPopover.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover.setVehicleModule

- Kind: method
- Signature: (self, newId, oldId, isRemove)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "newId", 
      "oldId", 
      "isRemove"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/FortReserveSelectPopover.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.INSPIRATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "onUnitCurfewChanged", 
    "onUnitErrorReceived", 
    "onUnitExtraChanged", 
    "onUnitFlagsChanged", 
    "onUnitMembersListChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerBecomeCreator", 
    "onUnitPlayerEnterOrLeaveArena", 
    "onUnitPlayerInfoChanged", 
    "onUnitPlayerNoLongerCreator", 
    "onUnitPlayerOnlineStatusChanged", 
    "onUnitPlayerProfileVehicleChanged", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerRolesChanged", 
    "onUnitPlayerStateChanged", 
    "onUnitPlayerVehDictChanged", 
    "onUnitPlayersListChanged", 
    "onUnitRejoin", 
    "onUnitRosterChanged", 
    "onUnitSearchFlagsChanged", 
    "onUnitSettingChanged", 
    "onUnitSizeChanged", 
    "onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.listener.IUnitIntroListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitCurfewChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitErrorReceived

- Kind: method
- Signature: (self, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorCode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitExtraChanged

- Kind: method
- Signature: (self, extra)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extra"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitFlagsChanged

- Kind: method
- Signature: (self, flags, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "flags", 
      "timeLeft"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerAdded

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerBecomeCreator

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerEnterOrLeaveArena

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerInfoChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerNoLongerCreator

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerOnlineStatusChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerProfileVehicleChanged

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDBID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerRemoved

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerRolesChanged

- Kind: method
- Signature: (self, pInfo, pPermissions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pInfo", 
      "pPermissions"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerStateChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerVehDictChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitRejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitSearchFlagsChanged

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitSettingChanged

- Kind: method
- Signature: (self, opCode, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "opCode", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitSizeChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vInfos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "vInfos"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover._logger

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

- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.CSReserveSelectEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FITTING_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.as_updateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.buyVehicleModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.listOverlayClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.onManageBattleAbilitiesClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.setAutoRearm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.setCurrentTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.setVehicleModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.showModuleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.upgradeVehicleModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover._FortReserveSelectPopover__buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover._FortReserveSelectPopover__buildModuleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover._FortReserveSelectPopover__buildReserveParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover._FortReserveSelectPopover__getReserveGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover.setCurrentTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover.setVehicleModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover — INHERITS → gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitCurfewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitErrorReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitExtraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitFlagsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitMembersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerBecomeCreator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerEnterOrLeaveArena (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerNoLongerCreator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerOnlineStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerRolesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitRejoin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitRosterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitSearchFlagsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitSizeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitVehiclesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitIntroListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover — IMPORTS → gui.Scaleform.daapi.view.lobby.rally.vo_converters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover — IMPORTS → gui.shared.items_parameters.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover — IMPORTS → gui.shared.items_parameters.params_helper (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:31:22Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 61 relationships.
