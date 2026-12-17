# gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view runtime API

- Module: gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:32:04Z
- Symbols: 81
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CameraMovementStates", 
    "CameraRelatedEvents", 
    "EVENT_BUS_SCOPE", 
    "GUI", 
    "IGuiLoader", 
    "IHangarSpace", 
    "LobbyVehicleMarkerView", 
    "LobbyVehicleMarkerViewMeta", 
    "Math", 
    "WindowLayer", 
    "WindowStatus", 
    "absolute_import", 
    "defaultdict", 
    "dependency", 
    "events", 
    "getVehicleClassTag", 
    "makeString", 
    "typing", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.CameraMovementStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FROM_OBJECT", 
    "MOVING_TO_OBJECT", 
    "ON_OBJECT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.CameraRelatedEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace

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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_LobbyVehicleMarkerView__LAYERS_WITHOUT_MARKERS", 
    "_LobbyVehicleMarkerView__beginCreateVehicleMarker", 
    "_LobbyVehicleMarkerView__createPlatoonMarker", 
    "_LobbyVehicleMarkerView__createVehicleMarker", 
    "_LobbyVehicleMarkerView__destroyAllMarkers", 
    "_LobbyVehicleMarkerView__destroyMarker", 
    "_LobbyVehicleMarkerView__getCorrectedHPGuiMatrix", 
    "_LobbyVehicleMarkerView__getVehicleInfo", 
    "_LobbyVehicleMarkerView__onCameraEntityUpdated", 
    "_LobbyVehicleMarkerView__onHeroTankLoaded", 
    "_LobbyVehicleMarkerView__onSpaceDestroy", 
    "_LobbyVehicleMarkerView__onWindowStatusChanged", 
    "_LobbyVehicleMarkerView__updateAllMarkersVisibility", 
    "_LobbyVehicleMarkerView__updateMarkerVisibility", 
    "_canShowMarkers", 
    "_dispose", 
    "_onHeroPlatoonTankDestroy", 
    "_onPlatoonTankLoaded", 
    "_populate", 
    "addCgfMarker", 
    "guiLoader", 
    "hangarSpace", 
    "removeCgfMarker"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__beginCreateVehicleMarker

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/lobby_vehicle_marker_view.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__createPlatoonMarker

- Kind: method
- Signature: (self, vehicle, playerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "playerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/lobby_vehicle_marker_view.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__createVehicleMarker

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/lobby_vehicle_marker_view.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__destroyAllMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/lobby_vehicle_marker_view.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__destroyMarker

- Kind: method
- Signature: (self, entityId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/lobby_vehicle_marker_view.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__getCorrectedHPGuiMatrix

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/lobby_vehicle_marker_view.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__getVehicleInfo

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/lobby_vehicle_marker_view.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__onCameraEntityUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/lobby_vehicle_marker_view.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__onHeroTankLoaded

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/lobby_vehicle_marker_view.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__onSpaceDestroy

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/lobby_vehicle_marker_view.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueID, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/lobby_vehicle_marker_view.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__updateAllMarkersVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/lobby_vehicle_marker_view.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__updateMarkerVisibility

- Kind: method
- Signature: (self, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/lobby_vehicle_marker_view.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._canShowMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/lobby_vehicle_marker_view.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/lobby_vehicle_marker_view.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._onHeroPlatoonTankDestroy

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/lobby_vehicle_marker_view.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._onPlatoonTankLoaded

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/lobby_vehicle_marker_view.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/lobby_vehicle_marker_view.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView.addCgfMarker

- Kind: method
- Signature: (self, entityId, markerComponent, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entityId", 
      "markerComponent", 
      "matrix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/lobby_vehicle_marker_view.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView.removeCgfMarker

- Kind: method
- Signature: (self, entityId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/lobby_vehicle_marker_view.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_createCustomMarkerS", 
    "as_createMarkerS", 
    "as_createPlatoonMarkerS", 
    "as_removeMarkerS", 
    "onMarkerClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta.as_createCustomMarkerS

- Kind: method
- Signature: (self, id, icon, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "id", 
      "icon", 
      "text"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/LobbyVehicleMarkerViewMeta.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta.as_createMarkerS

- Kind: method
- Signature: (self, id, vType, vName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "id", 
      "vType", 
      "vName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/LobbyVehicleMarkerViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta.as_createPlatoonMarkerS

- Kind: method
- Signature: (self, id, vType, pName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "id", 
      "vType", 
      "pName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/LobbyVehicleMarkerViewMeta.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta.as_removeMarkerS

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/LobbyVehicleMarkerViewMeta.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta.onMarkerClick

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/LobbyVehicleMarkerViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.WindowStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.getVehicleClassTag

- Kind: function
- Signature: (tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 3140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.makeString

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "key"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/i18n.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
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

- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.CameraMovementStates — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.CameraRelatedEvents — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.inited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.space (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.spaceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.spacePath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta.as_createCustomMarkerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta.as_createMarkerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta.as_createPlatoonMarkerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta.as_removeMarkerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta.onMarkerClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__beginCreateVehicleMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__createPlatoonMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__createVehicleMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__destroyAllMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__destroyMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__getCorrectedHPGuiMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__getVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__onCameraEntityUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__onHeroTankLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__onSpaceDestroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__onWindowStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__updateAllMarkersVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__updateMarkerVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._canShowMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._onHeroPlatoonTankDestroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._onPlatoonTankLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView.addCgfMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView.removeCgfMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView — INHERITS → gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view — IMPORTS → GUI (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view — IMPORTS → Math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:32:04Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 82 relationships.
