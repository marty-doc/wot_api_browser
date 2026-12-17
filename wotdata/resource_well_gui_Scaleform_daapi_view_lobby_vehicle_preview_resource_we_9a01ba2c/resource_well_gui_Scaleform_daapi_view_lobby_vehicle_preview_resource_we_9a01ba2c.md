# resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview runtime API

- Module: resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:59Z
- Symbols: 111
- Resources: 0

## Runtime symbols

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "IHangarSpace", 
    "IResourceWellController", 
    "RESOURCE_WELL_PREVIEW_SOUND_SPACE", 
    "ResourceWellVehiclePreview", 
    "SOUNDS", 
    "TabID", 
    "VEHPREVIEW_CONSTANTS", 
    "VehiclePreview", 
    "absolute_import", 
    "dependency", 
    "events"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.EVENT_BUS_SCOPE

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

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace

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

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace", 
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

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace", 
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

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace", 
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

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace", 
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

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace", 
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

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace", 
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

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace", 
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

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace", 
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

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace", 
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

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace", 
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

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace", 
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

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace", 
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

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace", 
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

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace", 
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

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace", 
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

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace", 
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

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace", 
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

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace", 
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

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace", 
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

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace", 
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

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "config", 
    "getAvailableRewards", 
    "getBalance", 
    "getCurrentPoints", 
    "getCurrentRewardID", 
    "getPurchaseMode", 
    "getReceivedRewardIDs", 
    "getRewardLeftCount", 
    "getRewardLimit", 
    "getRewardSequence", 
    "getRewardStyleID", 
    "getRewardVehicle", 
    "isActive", 
    "isEnabled", 
    "isFinished", 
    "isForbiddenAccount", 
    "isNotStarted", 
    "isParentRewardAvailable", 
    "isPaused", 
    "isRewardAvailable", 
    "isRewardCountAvailable", 
    "isRewardReceived", 
    "isRewardVehicle", 
    "isRewardsOver", 
    "isSeasonNumberDefault", 
    "isStarted", 
    "onEventUpdated", 
    "onNumberRequesterUpdated", 
    "onSettingsChanged", 
    "startNumberRequesters", 
    "stopNumberRequesters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getAvailableRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getCurrentRewardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getPurchaseMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getReceivedRewardIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getRewardLeftCount

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getRewardLimit

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getRewardSequence

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getRewardStyleID

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getRewardVehicle

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isForbiddenAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isNotStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isParentRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isRewardCountAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isRewardReceived

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isRewardVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isRewardsOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isSeasonNumberDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.startNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.stopNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.RESOURCE_WELL_PREVIEW_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_ResourceWellVehiclePreview__hangarSpace", 
    "_ResourceWellVehiclePreview__onEventStateUpdated", 
    "_ResourceWellVehiclePreview__onViewClosed", 
    "_ResourceWellVehiclePreview__onViewOpened", 
    "_ResourceWellVehiclePreview__resourceWell", 
    "_dispose", 
    "_getExitEvent", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "_processBackClick", 
    "setBottomPanel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._ResourceWellVehiclePreview__onEventStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/Scaleform/daapi/view/lobby/vehicle_preview/resource_well_preview.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._ResourceWellVehiclePreview__onViewClosed

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/Scaleform/daapi/view/lobby/vehicle_preview/resource_well_preview.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._ResourceWellVehiclePreview__onViewOpened

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/Scaleform/daapi/view/lobby/vehicle_preview/resource_well_preview.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/Scaleform/daapi/view/lobby/vehicle_preview/resource_well_preview.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._getExitEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/Scaleform/daapi/view/lobby/vehicle_preview/resource_well_preview.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/Scaleform/daapi/view/lobby/vehicle_preview/resource_well_preview.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/Scaleform/daapi/view/lobby/vehicle_preview/resource_well_preview.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._processBackClick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "resource_well/scripts/client/resource_well/gui/Scaleform/daapi/view/lobby/vehicle_preview/resource_well_preview.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview.setBottomPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/Scaleform/daapi/view/lobby/vehicle_preview/resource_well_preview.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.SOUNDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COMMON_ENTER", 
    "COMMON_EXIT", 
    "PREVIEW_ENTER", 
    "PREVIEW_EXIT", 
    "PREVIEW_SPACE", 
    "SPACE", 
    "STATE_PLACE", 
    "STATE_PLACE_GARAGE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.TabID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BASE_VEHICLE", 
    "NONE", 
    "PERSONAL_NUMBER_VEHICLE", 
    "STYLE", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VEHPREVIEW_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "BATTLE_BONUS", 
    "BOTTOM_PANEL_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_PY_ALIAS", 
    "BOTTOM_PANEL_PY_ALIAS", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_LINKAGE", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_PY_ALIAS", 
    "BOTTOM_PANEL_TRADE_IN_LINKAGE", 
    "BOTTOM_PANEL_TRADE_IN_PY_ALIAS", 
    "BOTTOM_PANEL_WELL", 
    "BOTTOM_PANEL_WELL_PY_ALIAS", 
    "BOTTOM_PANEL_WOT_PLUS_LINKAGE", 
    "BROWSE_LINKAGE", 
    "COLLECTIBLE", 
    "COLLECTIBLE_WITHOUT_MODULES", 
    "CREDIT_BONUS", 
    "CREW_BONUS", 
    "CREW_INFO_DATA_CLASS_NAME", 
    "CREW_INFO_LINKAGE", 
    "CREW_TAB_INJECT", 
    "ELITE_FACT_SHEET_DATA_CLASS_NAME", 
    "ELITE_FACT_SHEET_LINKAGE", 
    "FACT_SHEET_DATA_CLASS_NAME", 
    "FACT_SHEET_LINKAGE", 
    "MODULES_LINKAGE", 
    "MODULES_PY_ALIAS", 
    "PARAMETERS_PY_ALIAS", 
    "REGULAR", 
    "REPLACE_BONUS", 
    "TOP_PANEL_TABS_LINKAGE", 
    "TOP_PANEL_TABS_PY_ALIAS", 
    "TRADE_OFF_WIDGET_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_VehiclePreview__comparisonBasket", 
    "_VehiclePreview__fullUpdate", 
    "_VehiclePreview__getInfoPanelListDescription", 
    "_VehiclePreview__guiLoader", 
    "_VehiclePreview__handleWindowClose", 
    "_VehiclePreview__heroTanksControl", 
    "_VehiclePreview__onCompareBasketChanged", 
    "_VehiclePreview__onHangarCreateOrRefresh", 
    "_VehiclePreview__onOfferChanged", 
    "_VehiclePreview__onVehicleChanged", 
    "_VehiclePreview__onVehicleLoading", 
    "_VehiclePreview__onViewLoaded", 
    "_VehiclePreview__prepareItems", 
    "_VehiclePreview__settingsCore", 
    "_VehiclePreview__updateCrewTabLabel", 
    "_VehiclePreview__updateHeaderData", 
    "_VehiclePreview__updateModuleBullet", 
    "_VehiclePreview__updateTabsData", 
    "_createSelectableLogic", 
    "_dispose", 
    "_fade3DEntityAndHideTT", 
    "_getData", 
    "_getPrbEntityType", 
    "_hangarSpace", 
    "_highlight3DEntityAndShowTT", 
    "_itemsCache", 
    "_onInventoryChanged", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "_processBackClick", 
    "_resetPostProgressionBullet", 
    "closeView", 
    "handleSelectedEntityUpdated", 
    "onBackClick", 
    "onCompareClick", 
    "onGoToPostProgressionClick", 
    "onOpenInfoTab", 
    "setBottomPanel", 
    "setTopPanel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView", 
    "gui.Scaleform.daapi.view.meta.VehiclePreviewMeta.VehiclePreviewMeta"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__fullUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__getInfoPanelListDescription

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__handleWindowClose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onCompareBasketChanged

- Kind: method
- Signature: (self, changedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onHangarCreateOrRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onOfferChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onVehicleChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onVehicleLoading

- Kind: method
- Signature: (self, ctxEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctxEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onViewLoaded

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__prepareItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__updateCrewTabLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__updateHeaderData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__updateModuleBullet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__updateTabsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._createSelectableLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._fade3DEntityAndHideTT

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._highlight3DEntityAndShowTT

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._onInventoryChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._processBackClick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._resetPostProgressionBullet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 642, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.handleSelectedEntityUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.onBackClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.onCompareClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.onGoToPostProgressionClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.onOpenInfoTab

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.setBottomPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.setTopPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 229, 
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

- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.destroy (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.getAnchorParams (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.init (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.refreshSpace (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.removeVehicle (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.spaceLoading (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.updateVehicle (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_PROPERTY → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.inited (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_PROPERTY → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_PROPERTY → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.isModelLoaded (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_PROPERTY → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.isPremium (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_PROPERTY → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_PROPERTY → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.space (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_PROPERTY → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.spaceID (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_PROPERTY → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.spaceInited (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_PROPERTY → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.spacePath (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_PROPERTY → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.videoCameraController (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — DECLARES_PROPERTY → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace.visibilityMask (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — DECLARES_PROPERTY → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController.config (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.IResourceWellController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._ResourceWellVehiclePreview__onEventStateUpdated (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._ResourceWellVehiclePreview__onViewClosed (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._ResourceWellVehiclePreview__onViewOpened (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._dispose (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._getExitEvent (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._onRegisterFlashComponent (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._populate (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview._processBackClick (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview.setBottomPanel (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.ResourceWellVehiclePreview — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.SOUNDS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.TabID — INHERITS → enum.IntEnum (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VEHPREVIEW_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__fullUpdate (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__getInfoPanelListDescription (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__handleWindowClose (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onCompareBasketChanged (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onHangarCreateOrRefresh (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onOfferChanged (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onVehicleChanged (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onVehicleLoading (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__onViewLoaded (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__prepareItems (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__updateCrewTabLabel (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__updateHeaderData (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__updateModuleBullet (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._VehiclePreview__updateTabsData (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._createSelectableLogic (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._dispose (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._fade3DEntityAndHideTT (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._getData (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._getPrbEntityType (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._highlight3DEntityAndShowTT (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._onInventoryChanged (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._onRegisterFlashComponent (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._populate (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._processBackClick (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview._resetPostProgressionBullet (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.closeView (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.handleSelectedEntityUpdated (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.onBackClick (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.onCompareClick (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.onGoToPostProgressionClick (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.onOpenInfoTab (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.setBottomPanel (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview.setTopPanel (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — INHERITS → gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview.VehiclePreview — INHERITS → gui.Scaleform.daapi.view.meta.VehiclePreviewMeta.VehiclePreviewMeta (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview — IMPORTS → helpers.dependency (Runtime module namespace reference)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.resource_well_preview — IMPORTS → resource_well.gui.shared.events (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:59Z | runtime_introspection | Read-only REPL inventory: 111 symbols and 113 relationships.
