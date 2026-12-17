# cgf_components.hangar_camera_manager runtime API

- Module: cgf_components.hangar_camera_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:33Z
- Symbols: 224
- Resources: 0

## Runtime symbols

### cgf_components.hangar_camera_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "ActiveCameraComponent", 
    "BigWorld", 
    "CGF", 
    "CameraComponent", 
    "CameraFlightComponent", 
    "CameraMode", 
    "CameraRelatedEvents", 
    "DOFParams", 
    "DofComponent", 
    "Event", 
    "FlyByComponent", 
    "FovComponent", 
    "FovExtended", 
    "HangarCameraFlyby", 
    "HangarCameraIdle", 
    "HangarCameraParallax", 
    "HangarCameraSystem", 
    "HangarCameraYawFilter", 
    "IHangarSpace", 
    "IS_CLIENT", 
    "ISettingsCore", 
    "IdleComponent", 
    "Math", 
    "OrbitComponent", 
    "ParallaxComponent", 
    "ShiftComponent", 
    "TANK_CAMERA_NAMES", 
    "VehicleToCameraAlignmentComponent", 
    "WeakMethodProxy", 
    "_DEFAULT_MOTION_BLUR_", 
    "_DOFParams", 
    "_DOF_START_PROGRESS_", 
    "_DURATION_", 
    "_EASE_SQUARE_OUT", 
    "_FlightParams", 
    "_MouseMoveParams", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "division", 
    "first", 
    "g_eventBus", 
    "isAlmostEqual", 
    "logging", 
    "math", 
    "math_utils", 
    "namedtuple", 
    "partial", 
    "typing"
  ]
}

### cgf_components.hangar_camera_manager.ActiveCameraComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.hangar_camera_manager.CameraComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fluency", 
    "name", 
    "rotationSensitivity", 
    "zoomSensitivity"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.hangar_camera_manager.CameraComponent.fluency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.CameraComponent"
}

### cgf_components.hangar_camera_manager.CameraComponent.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.CameraComponent"
}

### cgf_components.hangar_camera_manager.CameraComponent.rotationSensitivity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.CameraComponent"
}

### cgf_components.hangar_camera_manager.CameraComponent.zoomSensitivity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.CameraComponent"
}

### cgf_components.hangar_camera_manager.CameraFlightComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "cameraName", 
    "duration", 
    "easing", 
    "motionBlur", 
    "points"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.hangar_camera_manager.CameraFlightComponent.cameraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.CameraFlightComponent"
}

### cgf_components.hangar_camera_manager.CameraFlightComponent.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.CameraFlightComponent"
}

### cgf_components.hangar_camera_manager.CameraFlightComponent.easing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.CameraFlightComponent"
}

### cgf_components.hangar_camera_manager.CameraFlightComponent.motionBlur

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.CameraFlightComponent"
}

### cgf_components.hangar_camera_manager.CameraFlightComponent.points

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.CameraFlightComponent"
}

### cgf_components.hangar_camera_manager.CameraMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "PLATOON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.hangar_camera_manager.CameraRelatedEvents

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

### cgf_components.hangar_camera_manager.DOFParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DOFParams(nearStart, nearDist, farStart, farDist)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "farDist", 
    "farStart", 
    "nearDist", 
    "nearStart"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### cgf_components.hangar_camera_manager.DOFParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.DOFParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.DOFParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DOFParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.DOFParams", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.DOFParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DOFParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.DOFParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### cgf_components.hangar_camera_manager.DOFParams.farDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.DOFParams"
}

### cgf_components.hangar_camera_manager.DOFParams.farStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.DOFParams"
}

### cgf_components.hangar_camera_manager.DOFParams.nearDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.DOFParams"
}

### cgf_components.hangar_camera_manager.DOFParams.nearStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.DOFParams"
}

### cgf_components.hangar_camera_manager.DofComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "farDist", 
    "farStart", 
    "nearDist", 
    "nearStart"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.hangar_camera_manager.DofComponent.farDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.DofComponent"
}

### cgf_components.hangar_camera_manager.DofComponent.farStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.DofComponent"
}

### cgf_components.hangar_camera_manager.DofComponent.nearDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.DofComponent"
}

### cgf_components.hangar_camera_manager.DofComponent.nearStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.DofComponent"
}

### cgf_components.hangar_camera_manager.FlyByComponent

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

### cgf_components.hangar_camera_manager.FovComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.hangar_camera_manager.FovComponent.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.FovComponent"
}

### cgf_components.hangar_camera_manager.FovExtended

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_FovExtended__getActualDefaultVerticalFov", 
    "_FovExtended__instance", 
    "_FovExtended__setEnabled", 
    "_FovExtended__setHorizontalFov", 
    "actualDefaultVerticalFov", 
    "arNormal", 
    "arWide", 
    "calculateVerticalFov", 
    "clampFov", 
    "enabled", 
    "getFovAbsoluteValue", 
    "horizontalFov", 
    "instance", 
    "refreshFov", 
    "resetFov", 
    "setFovByAbsoluteValue", 
    "setFovByMultiplier"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.hangar_camera_manager.FovExtended._FovExtended__getActualDefaultVerticalFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.FovExtended._FovExtended__setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.FovExtended._FovExtended__setHorizontalFov

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.FovExtended.actualDefaultVerticalFov

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended"
}

### cgf_components.hangar_camera_manager.FovExtended.calculateVerticalFov

- Kind: method
- Signature: (horizontalFovValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "horizontalFovValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.FovExtended.clampFov

- Kind: method
- Signature: (fov)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fov"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.FovExtended.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended"
}

### cgf_components.hangar_camera_manager.FovExtended.getFovAbsoluteValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.FovExtended.horizontalFov

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended"
}

### cgf_components.hangar_camera_manager.FovExtended.instance

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.FovExtended.refreshFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.FovExtended.resetFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.FovExtended.setFovByAbsoluteValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "horizontalFov", 
      "rampTime"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.FovExtended.setFovByMultiplier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.FovExtended", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "multiplier", 
      "rampTime"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraFlyby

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

### cgf_components.hangar_camera_manager.HangarCameraFlyby._HangarCameraFlyby__findFlybyComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraFlyby", 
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

### cgf_components.hangar_camera_manager.HangarCameraFlyby._HangarCameraFlyby__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraFlyby", 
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

### cgf_components.hangar_camera_manager.HangarCameraFlyby.activate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraFlyby", 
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

### cgf_components.hangar_camera_manager.HangarCameraFlyby.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraFlyby", 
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

### cgf_components.hangar_camera_manager.HangarCameraFlyby.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraFlyby", 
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

### cgf_components.hangar_camera_manager.HangarCameraFlyby.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraFlyby"
}

### cgf_components.hangar_camera_manager.HangarCameraIdle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "IdleParams", 
    "MAX_DT", 
    "TIME_OUT", 
    "_HangarCameraIdle__easeOutValue", 
    "_HangarCameraIdle__getHangarCamPeriodSetting", 
    "_HangarCameraIdle__onCameraForceDisable", 
    "_HangarCameraIdle__setCameraParams", 
    "_HangarCameraIdle__setStartParams", 
    "_HangarCameraIdle__sinValue", 
    "_HangarCameraIdle__startCameraIdle", 
    "_HangarCameraIdle__stopCameraIdle", 
    "_HangarCameraIdle__updateEasingOut", 
    "_HangarCameraIdle__updateIdleMovement", 
    "_HangarCameraIdle__updateValue", 
    "_onHangarCamPeriodChanged", 
    "activate", 
    "deactivate", 
    "destroy", 
    "initialize", 
    "isActive", 
    "setStartDelay"
  ], 
  "bases": [
    "gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener", 
    "helpers.CallbackDelayer.CallbackDelayer", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

### cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__easeOutValue

- Kind: method
- Signature: (self, startSpeed, prevValue, dt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "startSpeed", 
      "prevValue", 
      "dt"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__getHangarCamPeriodSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__onCameraForceDisable

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__setCameraParams

- Kind: method
- Signature: (self, yaw, pitch, dist)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "yaw", 
      "pitch", 
      "dist"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__setStartParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__sinValue

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__startCameraIdle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__stopCameraIdle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__updateEasingOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__updateIdleMovement

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__updateValue

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraIdle._onHangarCamPeriodChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraIdle.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraIdle.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraIdle.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraIdle.initialize

- Kind: method
- Signature: (self, easingInTime, pitchParams, distParams, yawPeriod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "easingInTime", 
      "pitchParams", 
      "distParams", 
      "yawPeriod"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraIdle.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraIdle.setStartDelay

- Kind: method
- Signature: (self, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delay"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraParallax

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR_POSITION_CLAMP_VALUE", 
    "MAX_DT", 
    "_HangarCameraParallax__checkToSkipUpdate", 
    "_HangarCameraParallax__getClampedCursor", 
    "_HangarCameraParallax__handleIdleCameraActivation", 
    "_HangarCameraParallax__handleKeyEvent", 
    "_HangarCameraParallax__onForceDisable", 
    "_HangarCameraParallax__onSettingsChanged", 
    "_HangarCameraParallax__update", 
    "activate", 
    "deactivate", 
    "destroy", 
    "initialize", 
    "isActive", 
    "onWindowAccessibilityChanged", 
    "setEnabled", 
    "settingsCore"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

### cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__checkToSkipUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__getClampedCursor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__handleIdleCameraActivation

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__onForceDisable

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraParallax.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraParallax.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraParallax.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraParallax.initialize

- Kind: method
- Signature: (self, distanceDelta, angelsDelta, smoothing)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "distanceDelta", 
      "angelsDelta", 
      "smoothing"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraParallax.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraParallax.onWindowAccessibilityChanged

- Kind: method
- Signature: (self, isAccessible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAccessible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraParallax.setEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "ActiveCameraAccess", 
    "ActiveCameraIterate", 
    "CameraAccess", 
    "CameraActivated", 
    "CameraFlightAccess", 
    "CameraIterate", 
    "DofAccess", 
    "FlyByAccess", 
    "FovAccess", 
    "IdleAccess", 
    "OrbitAccess", 
    "OrbitActivated", 
    "OrbitIterate", 
    "ParallaxAccess", 
    "Reactions", 
    "ShiftAccess", 
    "TransformAccess", 
    "VehicleToCameraAlignmentAccess", 
    "_HangarCameraSystem__activateDOF", 
    "_HangarCameraSystem__calculateDynamicFov", 
    "_HangarCameraSystem__deactivateCameraComponents", 
    "_HangarCameraSystem__handleLobbyViewMouseEvent", 
    "_HangarCameraSystem__interpolateDOF", 
    "_HangarCameraSystem__interpolateFOV", 
    "_HangarCameraSystem__normaliseAngle", 
    "_HangarCameraSystem__onCameraSwitched", 
    "_HangarCameraSystem__onFlybyFinished", 
    "_HangarCameraSystem__onSetFovSetting", 
    "_HangarCameraSystem__setCameraShift", 
    "_HangarCameraSystem__setupCamera", 
    "_HangarCameraSystem__setupFlightParams", 
    "_HangarCameraSystem__startFlight", 
    "_HangarCameraSystem__switchByCameraName", 
    "_hangarSpace", 
    "_settingsCore", 
    "activateCamera", 
    "activateCameraFlyby", 
    "cameraExists", 
    "deactivateCameraFlyby", 
    "enableMovementByMouse", 
    "enablePlatoonMode", 
    "findCameraGameObjectByName", 
    "getCameraFlyBy", 
    "getCurrentCameraName", 
    "isCameraAdded", 
    "isCameraSwitching", 
    "moveCamera", 
    "onCameraAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onOrbitCameraActivated", 
    "resetCameraTarget", 
    "setDOFParams", 
    "setMinDist", 
    "switchByCameraName", 
    "switchToTank", 
    "tick", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__activateDOF

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 824, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Kind: method
- Signature: (self, angle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "angle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Kind: method
- Signature: (self, shiftComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shiftComponent"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setupCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameObject", 
      "resetTransform", 
      "forceUpdate"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Kind: method
- Signature: (self, gameObject, prevCameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameObject", 
      "prevCameraName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__startFlight

- Kind: method
- Signature: (self, prevMatrix, targetMatrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevMatrix", 
      "targetMatrix"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "instantly", 
      "resetTransform", 
      "forceUpdate"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem.activateCamera

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem.activateCameraFlyby

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem.cameraExists

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem.deactivateCameraFlyby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem.enableMovementByMouse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enableRotation", 
      "enableZoom"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem.enablePlatoonMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem.findCameraGameObjectByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem.getCameraFlyBy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem.getCurrentCameraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem.isCameraAdded

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem.isCameraSwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem.moveCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "targetPos", 
      "yaw", 
      "pitch", 
      "distance", 
      "duration", 
      "distConstraints"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "0", 
      ""
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem.onCameraAdded

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraComponent"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem.onOrbitCameraActivated

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraComponent"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem.resetCameraTarget

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "duration", 
      "resetRotation", 
      "resetDistance"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem.setDOFParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enabled", 
      "dofParams"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem.setMinDist

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem.switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "instantly", 
      "resetTransform", 
      "forceUpdate"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem.switchToTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "instantly", 
      "resetTransform"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraYawFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HangarCameraYawFilter__normalize", 
    "_HangarCameraYawFilter__refresh", 
    "getNextYaw", 
    "toLimit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.hangar_camera_manager.HangarCameraYawFilter._HangarCameraYawFilter__normalize

- Kind: method
- Signature: (self, angle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraYawFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "angle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_yaw_filter.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraYawFilter._HangarCameraYawFilter__refresh

- Kind: method
- Signature: (self, angle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraYawFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "angle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_yaw_filter.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraYawFilter.getNextYaw

- Kind: method
- Signature: (self, currentYaw, targetYaw, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraYawFilter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currentYaw", 
      "targetYaw", 
      "delta"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_yaw_filter.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.HangarCameraYawFilter.toLimit

- Kind: method
- Signature: (self, inAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.HangarCameraYawFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inAngle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_yaw_filter.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.IHangarSpace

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

### cgf_components.hangar_camera_manager.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace", 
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

### cgf_components.hangar_camera_manager.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace", 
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

### cgf_components.hangar_camera_manager.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace", 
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

### cgf_components.hangar_camera_manager.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace", 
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

### cgf_components.hangar_camera_manager.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace", 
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

### cgf_components.hangar_camera_manager.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace", 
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

### cgf_components.hangar_camera_manager.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

### cgf_components.hangar_camera_manager.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

### cgf_components.hangar_camera_manager.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

### cgf_components.hangar_camera_manager.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

### cgf_components.hangar_camera_manager.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

### cgf_components.hangar_camera_manager.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace", 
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

### cgf_components.hangar_camera_manager.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace", 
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

### cgf_components.hangar_camera_manager.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace", 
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

### cgf_components.hangar_camera_manager.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace", 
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

### cgf_components.hangar_camera_manager.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace", 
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

### cgf_components.hangar_camera_manager.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace", 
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

### cgf_components.hangar_camera_manager.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

### cgf_components.hangar_camera_manager.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

### cgf_components.hangar_camera_manager.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

### cgf_components.hangar_camera_manager.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace", 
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

### cgf_components.hangar_camera_manager.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

### cgf_components.hangar_camera_manager.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace", 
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

### cgf_components.hangar_camera_manager.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace", 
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

### cgf_components.hangar_camera_manager.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace", 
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

### cgf_components.hangar_camera_manager.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace", 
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

### cgf_components.hangar_camera_manager.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace", 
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

### cgf_components.hangar_camera_manager.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace", 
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

### cgf_components.hangar_camera_manager.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace", 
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

### cgf_components.hangar_camera_manager.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

### cgf_components.hangar_camera_manager.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IHangarSpace"
}

### cgf_components.hangar_camera_manager.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.hangar_camera_manager.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.hangar_camera_manager.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

### cgf_components.hangar_camera_manager.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

### cgf_components.hangar_camera_manager.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

### cgf_components.hangar_camera_manager.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

### cgf_components.hangar_camera_manager.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore"
}

### cgf_components.hangar_camera_manager.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.IdleComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "distLimits", 
    "distPeriod", 
    "easingInTime", 
    "pitchLimits", 
    "pitchPeriod", 
    "yawPeriod"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.hangar_camera_manager.IdleComponent.distLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IdleComponent"
}

### cgf_components.hangar_camera_manager.IdleComponent.distPeriod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IdleComponent"
}

### cgf_components.hangar_camera_manager.IdleComponent.easingInTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IdleComponent"
}

### cgf_components.hangar_camera_manager.IdleComponent.pitchLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IdleComponent"
}

### cgf_components.hangar_camera_manager.IdleComponent.pitchPeriod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IdleComponent"
}

### cgf_components.hangar_camera_manager.IdleComponent.yawPeriod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.IdleComponent"
}

### cgf_components.hangar_camera_manager.OrbitComponent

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

### cgf_components.hangar_camera_manager.OrbitComponent.currentDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.OrbitComponent"
}

### cgf_components.hangar_camera_manager.OrbitComponent.currentPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.OrbitComponent"
}

### cgf_components.hangar_camera_manager.OrbitComponent.currentYaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.OrbitComponent"
}

### cgf_components.hangar_camera_manager.OrbitComponent.distLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.OrbitComponent"
}

### cgf_components.hangar_camera_manager.OrbitComponent.pitchLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.OrbitComponent"
}

### cgf_components.hangar_camera_manager.OrbitComponent.yawLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.OrbitComponent"
}

### cgf_components.hangar_camera_manager.ParallaxComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "angelsDelta", 
    "distanceDelta", 
    "smoothing"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.hangar_camera_manager.ParallaxComponent.angelsDelta

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.ParallaxComponent"
}

### cgf_components.hangar_camera_manager.ParallaxComponent.distanceDelta

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.ParallaxComponent"
}

### cgf_components.hangar_camera_manager.ParallaxComponent.smoothing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.ParallaxComponent"
}

### cgf_components.hangar_camera_manager.ShiftComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "pivotHalfTimeMultiplier", 
    "shiftPivotDistances", 
    "shiftPivotLows"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.hangar_camera_manager.ShiftComponent.pivotHalfTimeMultiplier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.ShiftComponent"
}

### cgf_components.hangar_camera_manager.ShiftComponent.shiftPivotDistances

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.ShiftComponent"
}

### cgf_components.hangar_camera_manager.ShiftComponent.shiftPivotLows

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hangar_camera_manager.ShiftComponent"
}

### cgf_components.hangar_camera_manager.VehicleToCameraAlignmentComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "serialName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.hangar_camera_manager.WeakMethodProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.hangar_camera_manager._DEFAULT_MOTION_BLUR_

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### cgf_components.hangar_camera_manager._DOFParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "active", 
    "farDist", 
    "farStart", 
    "nearDist", 
    "nearStart"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.hangar_camera_manager._DOF_START_PROGRESS_

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### cgf_components.hangar_camera_manager._DURATION_

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### cgf_components.hangar_camera_manager._EASE_SQUARE_OUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### cgf_components.hangar_camera_manager._FlightParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "duration", 
    "easing", 
    "motionBlur", 
    "route"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.hangar_camera_manager._MouseMoveParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "distConstraints", 
    "distLength", 
    "pitchConstraints", 
    "rotationSensitivity", 
    "setPivotShifts", 
    "shiftPivotDistances", 
    "shiftPivotLows", 
    "updateLength", 
    "yawConstraints", 
    "zoomSensitivity"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.hangar_camera_manager._MouseMoveParams.setPivotShifts

- Kind: method
- Signature: (self, shiftPivotLows, shiftPivotDistances)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager._MouseMoveParams", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shiftPivotLows", 
      "shiftPivotDistances"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager._MouseMoveParams.updateLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hangar_camera_manager._MouseMoveParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### cgf_components.hangar_camera_manager.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.isAlmostEqual

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "first", 
      "second", 
      "epsilon"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0.0004"
    ], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hangar_camera_manager.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### cgf_components.hangar_camera_manager.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgf_components.hangar_camera_manager.ActiveCameraComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.hangar_camera_manager.CameraComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.CameraComponent.fluency (Runtime property descriptor)
- cgf_components.hangar_camera_manager.CameraComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.CameraComponent.name (Runtime property descriptor)
- cgf_components.hangar_camera_manager.CameraComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.CameraComponent.rotationSensitivity (Runtime property descriptor)
- cgf_components.hangar_camera_manager.CameraComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.CameraComponent.zoomSensitivity (Runtime property descriptor)
- cgf_components.hangar_camera_manager.CameraComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.hangar_camera_manager.CameraFlightComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.CameraFlightComponent.cameraName (Runtime property descriptor)
- cgf_components.hangar_camera_manager.CameraFlightComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.CameraFlightComponent.duration (Runtime property descriptor)
- cgf_components.hangar_camera_manager.CameraFlightComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.CameraFlightComponent.easing (Runtime property descriptor)
- cgf_components.hangar_camera_manager.CameraFlightComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.CameraFlightComponent.motionBlur (Runtime property descriptor)
- cgf_components.hangar_camera_manager.CameraFlightComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.CameraFlightComponent.points (Runtime property descriptor)
- cgf_components.hangar_camera_manager.CameraFlightComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.hangar_camera_manager.CameraMode — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager.CameraRelatedEvents — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- cgf_components.hangar_camera_manager.DOFParams — DECLARES_METHOD → cgf_components.hangar_camera_manager.DOFParams._asdict (Runtime class dictionary)
- cgf_components.hangar_camera_manager.DOFParams — DECLARES_METHOD → cgf_components.hangar_camera_manager.DOFParams._make (Runtime class dictionary)
- cgf_components.hangar_camera_manager.DOFParams — DECLARES_METHOD → cgf_components.hangar_camera_manager.DOFParams._replace (Runtime class dictionary)
- cgf_components.hangar_camera_manager.DOFParams — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.DOFParams.farDist (Runtime property descriptor)
- cgf_components.hangar_camera_manager.DOFParams — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.DOFParams.farStart (Runtime property descriptor)
- cgf_components.hangar_camera_manager.DOFParams — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.DOFParams.nearDist (Runtime property descriptor)
- cgf_components.hangar_camera_manager.DOFParams — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.DOFParams.nearStart (Runtime property descriptor)
- cgf_components.hangar_camera_manager.DOFParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- cgf_components.hangar_camera_manager.DofComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.DofComponent.farDist (Runtime property descriptor)
- cgf_components.hangar_camera_manager.DofComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.DofComponent.farStart (Runtime property descriptor)
- cgf_components.hangar_camera_manager.DofComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.DofComponent.nearDist (Runtime property descriptor)
- cgf_components.hangar_camera_manager.DofComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.DofComponent.nearStart (Runtime property descriptor)
- cgf_components.hangar_camera_manager.DofComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.hangar_camera_manager.FlyByComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager.FovComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.FovComponent.value (Runtime property descriptor)
- cgf_components.hangar_camera_manager.FovComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.hangar_camera_manager.FovExtended — DECLARES_METHOD → cgf_components.hangar_camera_manager.FovExtended._FovExtended__getActualDefaultVerticalFov (Runtime class dictionary)
- cgf_components.hangar_camera_manager.FovExtended — DECLARES_METHOD → cgf_components.hangar_camera_manager.FovExtended._FovExtended__setEnabled (Runtime class dictionary)
- cgf_components.hangar_camera_manager.FovExtended — DECLARES_METHOD → cgf_components.hangar_camera_manager.FovExtended._FovExtended__setHorizontalFov (Runtime class dictionary)
- cgf_components.hangar_camera_manager.FovExtended — DECLARES_METHOD → cgf_components.hangar_camera_manager.FovExtended.calculateVerticalFov (Runtime class dictionary)
- cgf_components.hangar_camera_manager.FovExtended — DECLARES_METHOD → cgf_components.hangar_camera_manager.FovExtended.clampFov (Runtime class dictionary)
- cgf_components.hangar_camera_manager.FovExtended — DECLARES_METHOD → cgf_components.hangar_camera_manager.FovExtended.getFovAbsoluteValue (Runtime class dictionary)
- cgf_components.hangar_camera_manager.FovExtended — DECLARES_METHOD → cgf_components.hangar_camera_manager.FovExtended.instance (Runtime class dictionary)
- cgf_components.hangar_camera_manager.FovExtended — DECLARES_METHOD → cgf_components.hangar_camera_manager.FovExtended.refreshFov (Runtime class dictionary)
- cgf_components.hangar_camera_manager.FovExtended — DECLARES_METHOD → cgf_components.hangar_camera_manager.FovExtended.resetFov (Runtime class dictionary)
- cgf_components.hangar_camera_manager.FovExtended — DECLARES_METHOD → cgf_components.hangar_camera_manager.FovExtended.setFovByAbsoluteValue (Runtime class dictionary)
- cgf_components.hangar_camera_manager.FovExtended — DECLARES_METHOD → cgf_components.hangar_camera_manager.FovExtended.setFovByMultiplier (Runtime class dictionary)
- cgf_components.hangar_camera_manager.FovExtended — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.FovExtended.actualDefaultVerticalFov (Runtime property descriptor)
- cgf_components.hangar_camera_manager.FovExtended — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.FovExtended.enabled (Runtime property descriptor)
- cgf_components.hangar_camera_manager.FovExtended — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.FovExtended.horizontalFov (Runtime property descriptor)
- cgf_components.hangar_camera_manager.FovExtended — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager.HangarCameraFlyby — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraFlyby._HangarCameraFlyby__findFlybyComponent (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraFlyby — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraFlyby._HangarCameraFlyby__update (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraFlyby — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraFlyby.activate (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraFlyby — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraFlyby.deactivate (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraFlyby — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraFlyby.fini (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraFlyby — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.HangarCameraFlyby.isActive (Runtime property descriptor)
- cgf_components.hangar_camera_manager.HangarCameraFlyby — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager.HangarCameraIdle — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__easeOutValue (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__getHangarCamPeriodSetting (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__onCameraForceDisable (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__setCameraParams (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__setStartParams (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__sinValue (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__startCameraIdle (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__stopCameraIdle (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__updateEasingOut (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__updateIdleMovement (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraIdle._HangarCameraIdle__updateValue (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraIdle._onHangarCamPeriodChanged (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraIdle.activate (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraIdle.deactivate (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraIdle.destroy (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraIdle.initialize (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraIdle.isActive (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraIdle.setStartDelay (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraIdle — INHERITS → gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener (Runtime class __bases__)
- cgf_components.hangar_camera_manager.HangarCameraIdle — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- cgf_components.hangar_camera_manager.HangarCameraIdle — INHERITS → helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- cgf_components.hangar_camera_manager.HangarCameraParallax — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__checkToSkipUpdate (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__getClampedCursor (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__handleIdleCameraActivation (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__handleKeyEvent (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__onForceDisable (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__onSettingsChanged (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraParallax._HangarCameraParallax__update (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraParallax.activate (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraParallax.deactivate (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraParallax.destroy (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraParallax.initialize (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraParallax.isActive (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraParallax.onWindowAccessibilityChanged (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraParallax.setEnabled (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraParallax — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- cgf_components.hangar_camera_manager.HangarCameraParallax — INHERITS → helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem.activateCamera (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem.cameraExists (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem.moveCamera (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem.setMinDist (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem.switchToTank (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem.tick (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraSystem.update (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.hangar_camera_manager.HangarCameraYawFilter — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraYawFilter._HangarCameraYawFilter__normalize (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraYawFilter — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraYawFilter._HangarCameraYawFilter__refresh (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraYawFilter — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraYawFilter.getNextYaw (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraYawFilter — DECLARES_METHOD → cgf_components.hangar_camera_manager.HangarCameraYawFilter.toLimit (Runtime class dictionary)
- cgf_components.hangar_camera_manager.HangarCameraYawFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_METHOD → cgf_components.hangar_camera_manager.IHangarSpace.destroy (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_METHOD → cgf_components.hangar_camera_manager.IHangarSpace.getAnchorParams (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_METHOD → cgf_components.hangar_camera_manager.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_METHOD → cgf_components.hangar_camera_manager.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_METHOD → cgf_components.hangar_camera_manager.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_METHOD → cgf_components.hangar_camera_manager.IHangarSpace.init (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_METHOD → cgf_components.hangar_camera_manager.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_METHOD → cgf_components.hangar_camera_manager.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_METHOD → cgf_components.hangar_camera_manager.IHangarSpace.refreshSpace (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_METHOD → cgf_components.hangar_camera_manager.IHangarSpace.removeVehicle (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_METHOD → cgf_components.hangar_camera_manager.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_METHOD → cgf_components.hangar_camera_manager.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_METHOD → cgf_components.hangar_camera_manager.IHangarSpace.spaceLoading (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_METHOD → cgf_components.hangar_camera_manager.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_METHOD → cgf_components.hangar_camera_manager.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_METHOD → cgf_components.hangar_camera_manager.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_METHOD → cgf_components.hangar_camera_manager.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_METHOD → cgf_components.hangar_camera_manager.IHangarSpace.updateVehicle (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_METHOD → cgf_components.hangar_camera_manager.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_METHOD → cgf_components.hangar_camera_manager.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.IHangarSpace.inited (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.IHangarSpace.isModelLoaded (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.IHangarSpace.isPremium (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.IHangarSpace.space (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.IHangarSpace.spaceID (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.IHangarSpace.spaceInited (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.IHangarSpace.spacePath (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.IHangarSpace.videoCameraController (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IHangarSpace — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.IHangarSpace.visibilityMask (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager.ISettingsCore — DECLARES_METHOD → cgf_components.hangar_camera_manager.ISettingsCore.applySetting (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore — DECLARES_METHOD → cgf_components.hangar_camera_manager.ISettingsCore.applySettings (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore — DECLARES_METHOD → cgf_components.hangar_camera_manager.ISettingsCore.applyStorages (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore — DECLARES_METHOD → cgf_components.hangar_camera_manager.ISettingsCore.clear (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore — DECLARES_METHOD → cgf_components.hangar_camera_manager.ISettingsCore.clearStorages (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore — DECLARES_METHOD → cgf_components.hangar_camera_manager.ISettingsCore.confirmChanges (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore — DECLARES_METHOD → cgf_components.hangar_camera_manager.ISettingsCore.fini (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore — DECLARES_METHOD → cgf_components.hangar_camera_manager.ISettingsCore.getApplyMethod (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore — DECLARES_METHOD → cgf_components.hangar_camera_manager.ISettingsCore.getSetting (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore — DECLARES_METHOD → cgf_components.hangar_camera_manager.ISettingsCore.init (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore — DECLARES_METHOD → cgf_components.hangar_camera_manager.ISettingsCore.isSettingChanged (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore — DECLARES_METHOD → cgf_components.hangar_camera_manager.ISettingsCore.packSettings (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore — DECLARES_METHOD → cgf_components.hangar_camera_manager.ISettingsCore.previewSetting (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore — DECLARES_METHOD → cgf_components.hangar_camera_manager.ISettingsCore.revertSettings (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore — DECLARES_METHOD → cgf_components.hangar_camera_manager.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore — DECLARES_METHOD → cgf_components.hangar_camera_manager.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- cgf_components.hangar_camera_manager.ISettingsCore — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.ISettingsCore.interfaceScale (Runtime property descriptor)
- cgf_components.hangar_camera_manager.ISettingsCore — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.ISettingsCore.isReady (Runtime property descriptor)
- cgf_components.hangar_camera_manager.ISettingsCore — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.ISettingsCore.options (Runtime property descriptor)
- cgf_components.hangar_camera_manager.ISettingsCore — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.ISettingsCore.serverSettings (Runtime property descriptor)
- cgf_components.hangar_camera_manager.ISettingsCore — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.ISettingsCore.storages (Runtime property descriptor)
- cgf_components.hangar_camera_manager.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager.IdleComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.IdleComponent.distLimits (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IdleComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.IdleComponent.distPeriod (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IdleComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.IdleComponent.easingInTime (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IdleComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.IdleComponent.pitchLimits (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IdleComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.IdleComponent.pitchPeriod (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IdleComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.IdleComponent.yawPeriod (Runtime property descriptor)
- cgf_components.hangar_camera_manager.IdleComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.hangar_camera_manager.OrbitComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.OrbitComponent.currentDist (Runtime property descriptor)
- cgf_components.hangar_camera_manager.OrbitComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.OrbitComponent.currentPitch (Runtime property descriptor)
- cgf_components.hangar_camera_manager.OrbitComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.OrbitComponent.currentYaw (Runtime property descriptor)
- cgf_components.hangar_camera_manager.OrbitComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.OrbitComponent.distLimits (Runtime property descriptor)
- cgf_components.hangar_camera_manager.OrbitComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.OrbitComponent.pitchLimits (Runtime property descriptor)
- cgf_components.hangar_camera_manager.OrbitComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.OrbitComponent.yawLimits (Runtime property descriptor)
- cgf_components.hangar_camera_manager.OrbitComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.hangar_camera_manager.ParallaxComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.ParallaxComponent.angelsDelta (Runtime property descriptor)
- cgf_components.hangar_camera_manager.ParallaxComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.ParallaxComponent.distanceDelta (Runtime property descriptor)
- cgf_components.hangar_camera_manager.ParallaxComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.ParallaxComponent.smoothing (Runtime property descriptor)
- cgf_components.hangar_camera_manager.ParallaxComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.hangar_camera_manager.ShiftComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.ShiftComponent.pivotHalfTimeMultiplier (Runtime property descriptor)
- cgf_components.hangar_camera_manager.ShiftComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.ShiftComponent.shiftPivotDistances (Runtime property descriptor)
- cgf_components.hangar_camera_manager.ShiftComponent — DECLARES_PROPERTY → cgf_components.hangar_camera_manager.ShiftComponent.shiftPivotLows (Runtime property descriptor)
- cgf_components.hangar_camera_manager.ShiftComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.hangar_camera_manager.VehicleToCameraAlignmentComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager.WeakMethodProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager._DOFParams — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager._FlightParams — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager._MouseMoveParams — DECLARES_METHOD → cgf_components.hangar_camera_manager._MouseMoveParams.setPivotShifts (Runtime class dictionary)
- cgf_components.hangar_camera_manager._MouseMoveParams — DECLARES_METHOD → cgf_components.hangar_camera_manager._MouseMoveParams.updateLength (Runtime class dictionary)
- cgf_components.hangar_camera_manager._MouseMoveParams — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hangar_camera_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components.hangar_camera_manager — IMPORTS → BigWorld (Runtime module namespace reference)
- cgf_components.hangar_camera_manager — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.hangar_camera_manager — IMPORTS → Event (Runtime module namespace reference)
- cgf_components.hangar_camera_manager — IMPORTS → Math (Runtime module namespace reference)
- cgf_components.hangar_camera_manager — IMPORTS → helpers.dependency (Runtime module namespace reference)
- cgf_components.hangar_camera_manager — IMPORTS → logging (Runtime module namespace reference)
- cgf_components.hangar_camera_manager — IMPORTS → math (Runtime module namespace reference)
- cgf_components.hangar_camera_manager — IMPORTS → math_utils (Runtime module namespace reference)
- cgf_components.hangar_camera_manager — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:33Z | runtime_introspection | Read-only REPL inventory: 224 symbols and 227 relationships.
