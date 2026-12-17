# gui.hangar_cameras.hangar_camera_sounds runtime API

- Module: gui.hangar_cameras.hangar_camera_sounds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:40Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### gui.hangar_cameras.hangar_camera_sounds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CameraMovementStates", 
    "CameraRelatedEvents", 
    "HangarCameraSounds", 
    "IHangarCameraSounds", 
    "IHangarSpace", 
    "SoundGroupsInstance", 
    "WWISE", 
    "dependency", 
    "g_eventBus"
  ]
}

### gui.hangar_cameras.hangar_camera_sounds.CameraMovementStates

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

### gui.hangar_cameras.hangar_camera_sounds.CameraRelatedEvents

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

### gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_CameraStates", 
    "_HangarCameraSounds__handleEntityUpdated", 
    "_HangarCameraSounds__handleIdleCameraActivation", 
    "_HangarCameraSounds__playMotionSounds", 
    "_MoveCameraEvents", 
    "_SelectedVehicleStates", 
    "fini", 
    "hangarSpace", 
    "init", 
    "playMotionToMain", 
    "playMotionToObject"
  ], 
  "bases": [
    "skeletons.gui.hangar_cameras.IHangarCameraSounds"
  ]
}

### gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds._HangarCameraSounds__handleEntityUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_sounds.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds._HangarCameraSounds__handleIdleCameraActivation

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_sounds.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds._HangarCameraSounds__playMotionSounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isMainView", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_sounds.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_sounds.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_sounds.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds.playMotionToMain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_sounds.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds.playMotionToObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_sounds.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_sounds.IHangarCameraSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fini", 
    "init", 
    "playMotionToMain", 
    "playMotionToObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_cameras.hangar_camera_sounds.IHangarCameraSounds.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarCameraSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/hangar_cameras.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_sounds.IHangarCameraSounds.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarCameraSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/hangar_cameras.py", 
    "first_line": 2, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_sounds.IHangarCameraSounds.playMotionToMain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarCameraSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/hangar_cameras.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_sounds.IHangarCameraSounds.playMotionToObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarCameraSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/hangar_cameras.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace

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

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace"
}

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace"
}

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace"
}

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace"
}

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace"
}

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace"
}

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace"
}

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace"
}

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace"
}

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace"
}

### gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_sounds.IHangarSpace"
}

### gui.hangar_cameras.hangar_camera_sounds.SoundGroupsInstance

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "_SoundGroups__viewPlayModeParam", 
      "type": "_WWISE.RTPCValue"
    }, 
    {
      "name": "_SoundGroups__masterVolume", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_SoundGroups__activeStingerPriority", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_SoundGroups__spaceID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SoundGroups__muffledByReplay", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_SoundGroups__handleInside", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_SoundGroups__muffledVolume", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_SoundGroups__categories", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_SoundGroups__activeStinger", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_SoundGroups__enableStatus", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SoundGroups__muffled", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_SoundGroups__activeTrack", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_SoundGroups__volumeByCategory", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_SoundGroups__handleOutside", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_SoundGroups__soundModes", 
      "type": "SoundGroups.SoundModes"
    }
  ], 
  "class": "SoundGroups.SoundGroups"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.hangar_cameras.hangar_camera_sounds.CameraMovementStates — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_sounds.CameraRelatedEvents — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds._HangarCameraSounds__handleEntityUpdated (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds._HangarCameraSounds__handleIdleCameraActivation (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds._HangarCameraSounds__playMotionSounds (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds.fini (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds.init (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds.playMotionToMain (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds.playMotionToObject (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.HangarCameraSounds — INHERITS → skeletons.gui.hangar_cameras.IHangarCameraSounds (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_sounds.IHangarCameraSounds — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarCameraSounds.fini (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarCameraSounds — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarCameraSounds.init (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarCameraSounds — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarCameraSounds.playMotionToMain (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarCameraSounds — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarCameraSounds.playMotionToObject (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarCameraSounds — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.destroy (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.init (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.inited (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.isPremium (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.space (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.spaceID (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.spacePath (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_sounds.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_sounds.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_sounds — EXPOSES_RUNTIME_INSTANCE → SoundGroups.SoundGroups (Instance found in module global namespace)
- gui.hangar_cameras.hangar_camera_sounds — IMPORTS → WWISE (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_sounds — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:40Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 50 relationships.
