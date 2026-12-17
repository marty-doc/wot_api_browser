# gui.hangar_cameras.hangar_camera_flyby runtime API

- Module: gui.hangar_cameras.hangar_camera_flyby
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:38Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### gui.hangar_cameras.hangar_camera_flyby

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "CGF", 
    "CallbackDelayer", 
    "ComponentProperty", 
    "FlyByComponent", 
    "HangarCameraFlyby", 
    "IHangarSpace", 
    "Math", 
    "TimeDeltaMeter", 
    "_FlybyEasing", 
    "_MAX_DT", 
    "_PitchDistEasing", 
    "_YawEasing", 
    "_logger", 
    "dependency", 
    "logging", 
    "math", 
    "math_utils", 
    "registerComponent"
  ]
}

### gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_flyby.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_cameras.hangar_camera_flyby.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_flyby.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.ComponentProperty"
}

### gui.hangar_cameras.hangar_camera_flyby.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.ComponentProperty"
}

### gui.hangar_cameras.hangar_camera_flyby.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.ComponentProperty"
}

### gui.hangar_cameras.hangar_camera_flyby.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.ComponentProperty"
}

### gui.hangar_cameras.hangar_camera_flyby.FlyByComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "category", 
    "distance", 
    "domain", 
    "duration", 
    "editorTitle", 
    "pitch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_HangarCameraFlyby__callback", 
    "_HangarCameraFlyby__callbackDelayer", 
    "_HangarCameraFlyby__camera", 
    "_HangarCameraFlyby__distEasing", 
    "_HangarCameraFlyby__findFlybyComponent", 
    "_HangarCameraFlyby__hangarSpace", 
    "_HangarCameraFlyby__isActive", 
    "_HangarCameraFlyby__pitchEasing", 
    "_HangarCameraFlyby__timeDeltaMeter", 
    "_HangarCameraFlyby__timeFromStart", 
    "_HangarCameraFlyby__update", 
    "_HangarCameraFlyby__yawEasing", 
    "activate", 
    "deactivate", 
    "fini", 
    "isActive"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby._HangarCameraFlyby__findFlybyComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_flyby.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby._HangarCameraFlyby__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_flyby.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby.activate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_flyby.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_flyby.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_flyby.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby"
}

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace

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

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace", 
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

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

### gui.hangar_cameras.hangar_camera_flyby.TimeDeltaMeter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "measureDeltaTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_cameras.hangar_camera_flyby.TimeDeltaMeter.measureDeltaTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.TimeDeltaMeter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_flyby._FlybyEasing

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_cameras.hangar_camera_flyby._FlybyEasing.update

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby._FlybyEasing", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "time"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_flyby.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_flyby._MAX_DT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.hangar_cameras.hangar_camera_flyby._PitchDistEasing

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "update"
  ], 
  "bases": [
    "gui.hangar_cameras.hangar_camera_flyby._FlybyEasing"
  ]
}

### gui.hangar_cameras.hangar_camera_flyby._PitchDistEasing.update

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby._PitchDistEasing", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "time"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_flyby.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_flyby._YawEasing

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "update"
  ], 
  "bases": [
    "gui.hangar_cameras.hangar_camera_flyby._FlybyEasing"
  ]
}

### gui.hangar_cameras.hangar_camera_flyby._YawEasing.update

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby._YawEasing", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "time"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_flyby.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_flyby._logger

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

### gui.hangar_cameras.hangar_camera_flyby.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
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

- gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer.destroy (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_flyby.ComponentProperty — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.ComponentProperty.applyIndex (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.ComponentProperty — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_flyby.ComponentProperty.index (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.ComponentProperty — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_flyby.ComponentProperty.metadata (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.ComponentProperty — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_flyby.ComponentProperty.name (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.ComponentProperty — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_flyby.ComponentProperty.ownerName (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_flyby.FlyByComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby._HangarCameraFlyby__findFlybyComponent (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby._HangarCameraFlyby__update (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby.activate (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby.deactivate (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby.fini (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby.isActive (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.destroy (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.init (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.inited (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.isPremium (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.space (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.spaceID (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.spacePath (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_flyby.TimeDeltaMeter — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby.TimeDeltaMeter.measureDeltaTime (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.TimeDeltaMeter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_flyby._FlybyEasing — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby._FlybyEasing.update (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby._FlybyEasing — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_flyby._PitchDistEasing — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby._PitchDistEasing.update (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby._PitchDistEasing — INHERITS → gui.hangar_cameras.hangar_camera_flyby._FlybyEasing (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_flyby._YawEasing — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_flyby._YawEasing.update (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby._YawEasing — INHERITS → gui.hangar_cameras.hangar_camera_flyby._FlybyEasing (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_flyby — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.hangar_cameras.hangar_camera_flyby — IMPORTS → CGF (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_flyby — IMPORTS → Math (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_flyby — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_flyby — IMPORTS → logging (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_flyby — IMPORTS → math (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_flyby — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:38Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 68 relationships.
