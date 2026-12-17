# holiday_ops.helpers.ho_navigation_helper runtime API

- Module: holiday_ops.helpers.ho_navigation_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:20Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### holiday_ops.helpers.ho_navigation_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "HolidayOpsEvent", 
    "HolidayOpsNavigation", 
    "HolidayOpsNavigationHelper", 
    "IHangarSpace", 
    "LobbySimpleEvent", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "g_eventBus", 
    "isAsync", 
    "showHolidayOpsMainView", 
    "switchHolidayOpsView"
  ]
}

### holiday_ops.helpers.ho_navigation_helper.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "SWITCH_HOLIDAY_OPS_VIEW"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_navigationState", 
    "clear", 
    "closeMainViewInProcess", 
    "getCurrentMenuName", 
    "getCurrentObject", 
    "getNavigationState", 
    "onVSEObjectChanged", 
    "setCurrentMenuName", 
    "setObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.clear

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.closeMainViewInProcess

- Kind: method
- Signature: (cls, isClose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "isClose"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.getCurrentMenuName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.getCurrentObject

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.getNavigationState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.setCurrentMenuName

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.setObject

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HolidayOpsNavigationHelper__onSwitchEvent", 
    "clear", 
    "hangarSpace", 
    "onLobbyInited"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper._HolidayOpsNavigationHelper__onSwitchEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_navigation_helper.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper.onLobbyInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_navigation_helper.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

### holiday_ops.helpers.ho_navigation_helper.LobbySimpleEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BATTLE_RESULTS_POSTED", 
    "BATTLE_RESULTS_PROCESSED", 
    "BATTLE_RESULTS_SHOW_QUEST", 
    "CHANGE_SOUND_ENVIRONMENT", 
    "CLOSE_HELPLAYOUT", 
    "EVENTS_UPDATED", 
    "HIDE_HANGAR", 
    "NOTIFY_CURSOR_DRAGGING", 
    "NOTIFY_CURSOR_OVER_3DSCENE", 
    "NOTIFY_SPACE_MOVED", 
    "PREMIUM_BOUGHT", 
    "PREMIUM_XP_BONUS_CHANGED", 
    "SHOW_HELPLAYOUT", 
    "UPDATE_TANK_PARAMS", 
    "VEHICLE_PREVIEW_HIDDEN", 
    "WAITING_HIDDEN", 
    "WAITING_SHOWN"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### holiday_ops.helpers.ho_navigation_helper.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.isAsync

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_navigation_helper.showHolidayOpsMainView

- Kind: function
- Signature: (objectName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "objectName"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/shared/event_dispatcher.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.helpers.ho_navigation_helper.switchHolidayOpsView

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "objectName", 
      "executeBeforeSwitch"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_navigation_helper.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.helpers.ho_navigation_helper.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper._HolidayOpsNavigationHelper__onSwitchEvent (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper.onLobbyInited (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.closeMainViewInProcess (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.getCurrentMenuName (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.getCurrentObject (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.getNavigationState (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.setCurrentMenuName (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.setObject (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.destroy (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.getAnchorParams (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.init (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.refreshSpace (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.removeVehicle (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.spaceLoading (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.updateVehicle (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_METHOD → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_PROPERTY → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.inited (Runtime property descriptor)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_PROPERTY → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_PROPERTY → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.isModelLoaded (Runtime property descriptor)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_PROPERTY → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.isPremium (Runtime property descriptor)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_PROPERTY → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_PROPERTY → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.space (Runtime property descriptor)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_PROPERTY → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.spaceID (Runtime property descriptor)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_PROPERTY → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.spaceInited (Runtime property descriptor)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_PROPERTY → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.spacePath (Runtime property descriptor)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_PROPERTY → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.videoCameraController (Runtime property descriptor)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — DECLARES_PROPERTY → holiday_ops.helpers.ho_navigation_helper.IHangarSpace.visibilityMask (Runtime property descriptor)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_navigation_helper.LobbySimpleEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.helpers.ho_navigation_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:56:20Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 48 relationships.
