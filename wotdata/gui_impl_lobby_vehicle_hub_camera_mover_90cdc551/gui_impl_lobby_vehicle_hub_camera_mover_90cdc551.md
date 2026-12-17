# gui.impl.lobby.vehicle_hub.camera_mover runtime API

- Module: gui.impl.lobby.vehicle_hub.camera_mover
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:47Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### gui.impl.lobby.vehicle_hub.camera_mover

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CGF", 
    "CameraMover", 
    "IHangarSpace", 
    "OrbitComponent", 
    "VehicleHubCameraMover", 
    "absolute_import", 
    "dependency", 
    "math", 
    "reduceToPI"
  ]
}

### gui.impl.lobby.vehicle_hub.camera_mover.CameraMover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "moveCamera", 
    "moveCameraFailed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.vehicle_hub.camera_mover.CameraMover.moveCamera

- Kind: method
- Signature: (self, cameraManager, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.CameraMover", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cameraManager", 
      "cameraName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/subhangar/subhangar_state_groups.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.camera_mover.CameraMover.moveCameraFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.CameraMover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/subhangar/subhangar_state_groups.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace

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

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace", 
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

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace", 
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

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace", 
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

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace", 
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

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace", 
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

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace", 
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

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace", 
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

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace", 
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

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace", 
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

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace", 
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

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace", 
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

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace", 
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

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace", 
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

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace", 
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

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace", 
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

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace", 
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

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace", 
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

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace", 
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

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace", 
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

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace", 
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

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

### gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "currentDist", 
    "currentPitch", 
    "currentYaw", 
    "distLimits", 
    "pitchLimits", 
    "yawLimits"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.currentDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent"
}

### gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.currentPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent"
}

### gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.currentYaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent"
}

### gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.distLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent"
}

### gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.pitchLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent"
}

### gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.yawLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent"
}

### gui.impl.lobby.vehicle_hub.camera_mover.VehicleHubCameraMover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_VehicleHubCameraMover__hangarSpace", 
    "moveCamera"
  ], 
  "bases": [
    "gui.subhangar.subhangar_state_groups.CameraMover"
  ]
}

### gui.impl.lobby.vehicle_hub.camera_mover.VehicleHubCameraMover.moveCamera

- Kind: method
- Signature: (self, cameraManager, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.VehicleHubCameraMover", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cameraManager", 
      "cameraName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/camera_mover.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.camera_mover.reduceToPI

- Kind: function
- Signature: (inAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "inAngle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/math_utils.py", 
    "first_line": 420, 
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

- gui.impl.lobby.vehicle_hub.camera_mover.CameraMover — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.camera_mover.CameraMover.moveCamera (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.CameraMover — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.camera_mover.CameraMover.moveCameraFailed (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.CameraMover — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.currentDist (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.currentPitch (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.currentYaw (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.distLimits (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.pitchLimits (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.yawLimits (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.camera_mover.VehicleHubCameraMover — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.camera_mover.VehicleHubCameraMover.moveCamera (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.VehicleHubCameraMover — INHERITS → gui.subhangar.subhangar_state_groups.CameraMover (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.camera_mover — IMPORTS → CGF (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.camera_mover — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.camera_mover — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:47Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 47 relationships.
