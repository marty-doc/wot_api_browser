# gui.hangar_cameras.c11n_hangar_camera_manager runtime API

- Module: gui.hangar_cameras.c11n_hangar_camera_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:38Z
- Symbols: 189
- Resources: 0

## Runtime symbols

### gui.hangar_cameras.c11n_hangar_camera_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "BigWorld", 
    "C11nCameraModes", 
    "C11nHangarCameraManager", 
    "CGF", 
    "CUSTOMIZATION_CAMERA_NAME", 
    "DOFParams", 
    "EASING_TRANSITION_DURATION", 
    "GUI_ITEM_TYPE", 
    "HangarCameraSystem", 
    "ICustomizationService", 
    "IHangarSpace", 
    "ISettingsCore", 
    "Math", 
    "TankPartIndexes", 
    "TankPartNames", 
    "TimeDeltaMeter", 
    "_ATTACHMENT_MAX_PITCH", 
    "_CLOSE_DIST_CONSTRAINTS", 
    "_PROJECTION_DECALS_DIR_CLIP_COS", 
    "_STYLE_INFO_MAX_CAMERA_DIST", 
    "_STYLE_INFO_MAX_VEHICLE_HEIGHT", 
    "_STYLE_INFO_MAX_VEHICLE_WIDTH", 
    "_STYLE_INFO_PITCH", 
    "_STYLE_INFO_VEHICLE_SCREEN_X_SHIFT", 
    "_STYLE_INFO_YAW", 
    "_VERTICAL_EPSILON", 
    "_VERTICAL_OFFSET", 
    "_WORLD_UP", 
    "copy", 
    "dependency", 
    "extendBoundingBox", 
    "getCenterFromBox", 
    "isLowPreset", 
    "math", 
    "math_utils"
  ]
}

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nCameraModes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ANCHOR", 
    "EMBLEM", 
    "PREVIEW", 
    "START_STATE", 
    "STYLE_INFO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_C11nHangarCameraManager__getCameraYawPitch", 
    "_C11nHangarCameraManager__getStyleInfoDOFParams", 
    "_C11nHangarCameraManager__rotateTurretAndGun", 
    "_hangarSpace", 
    "_service", 
    "_settingsCore", 
    "currentMode", 
    "enableMovementByMouse", 
    "fini", 
    "init", 
    "isStyleInfo", 
    "locateCameraOnAnchor", 
    "locateCameraOnDecal", 
    "locateCameraToStyleInfoPreview", 
    "resetCustomizationCamera", 
    "vEntity"
  ], 
  "bases": [
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager._C11nHangarCameraManager__getCameraYawPitch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "up", 
      "normal", 
      "clipCos", 
      "maxPitch"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/hangar_cameras/c11n_hangar_camera_manager.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager._C11nHangarCameraManager__getStyleInfoDOFParams

- Kind: method
- Signature: (self, cameraPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraPos"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/c11n_hangar_camera_manager.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager._C11nHangarCameraManager__rotateTurretAndGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/hangar_cameras/c11n_hangar_camera_manager.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.currentMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.enableMovementByMouse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enableRotation", 
      "enableZoom"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/hangar_cameras/c11n_hangar_camera_manager.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/c11n_hangar_camera_manager.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/c11n_hangar_camera_manager.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.isStyleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/c11n_hangar_camera_manager.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.locateCameraOnAnchor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "position", 
      "normal", 
      "up", 
      "slotId", 
      "forceRotate", 
      "customConstraints"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/hangar_cameras/c11n_hangar_camera_manager.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.locateCameraOnDecal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "location", 
      "width", 
      "slotId", 
      "relativeSize", 
      "forceRotate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0.5", 
      "False"
    ], 
    "filename": "scripts/client/gui/hangar_cameras/c11n_hangar_camera_manager.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.locateCameraToStyleInfoPreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/c11n_hangar_camera_manager.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.resetCustomizationCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "resetRotation", 
      "resetDistance"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/hangar_cameras/c11n_hangar_camera_manager.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.vEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.CUSTOMIZATION_CAMERA_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams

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

### gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DOFParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DOFParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams.farDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams.farStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams.nearDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams.nearStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.EASING_TRANSITION_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem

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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__activateDOF

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Kind: method
- Signature: (self, angle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Kind: method
- Signature: (self, shiftComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setupCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Kind: method
- Signature: (self, gameObject, prevCameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__startFlight

- Kind: method
- Signature: (self, prevMatrix, targetMatrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.activateCamera

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.activateCameraFlyby

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.cameraExists

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.deactivateCameraFlyby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.enableMovementByMouse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.enablePlatoonMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.findCameraGameObjectByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.getCameraFlyBy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.getCurrentCameraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.isCameraAdded

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.isCameraSwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.moveCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.onCameraAdded

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.onOrbitCameraActivated

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.resetCameraTarget

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.setDOFParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.setMinDist

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.switchToTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "season", 
      "modeId", 
      "tabId", 
      "source", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "areaId", 
      "slotId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "outfit", 
      "style", 
      "vehCD", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback", 
      "season", 
      "modeId", 
      "tabId", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace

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

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore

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

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager.TankPartIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_cameras.c11n_hangar_camera_manager.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.TankPartIndexes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.TankPartNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_cameras.c11n_hangar_camera_manager.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.TankPartNames", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "partName", 
      "isAlive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.TankPartNames", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.TimeDeltaMeter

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

### gui.hangar_cameras.c11n_hangar_camera_manager.TimeDeltaMeter.measureDeltaTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.TimeDeltaMeter", 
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

### gui.hangar_cameras.c11n_hangar_camera_manager._ATTACHMENT_MAX_PITCH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.hangar_cameras.c11n_hangar_camera_manager._PROJECTION_DECALS_DIR_CLIP_COS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.hangar_cameras.c11n_hangar_camera_manager._STYLE_INFO_MAX_CAMERA_DIST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.hangar_cameras.c11n_hangar_camera_manager._STYLE_INFO_MAX_VEHICLE_HEIGHT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.hangar_cameras.c11n_hangar_camera_manager._STYLE_INFO_MAX_VEHICLE_WIDTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.hangar_cameras.c11n_hangar_camera_manager._STYLE_INFO_PITCH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.hangar_cameras.c11n_hangar_camera_manager._STYLE_INFO_VEHICLE_SCREEN_X_SHIFT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.hangar_cameras.c11n_hangar_camera_manager._STYLE_INFO_YAW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.hangar_cameras.c11n_hangar_camera_manager._VERTICAL_EPSILON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.hangar_cameras.c11n_hangar_camera_manager.extendBoundingBox

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "a", 
      "b"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/math_utils.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.getCenterFromBox

- Kind: function
- Signature: (aabb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "aabb"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/math_utils.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.c11n_hangar_camera_manager.isLowPreset

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 285, 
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

- gui.hangar_cameras.c11n_hangar_camera_manager.C11nCameraModes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager._C11nHangarCameraManager__getCameraYawPitch (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager._C11nHangarCameraManager__getStyleInfoDOFParams (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager._C11nHangarCameraManager__rotateTurretAndGun (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.enableMovementByMouse (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.fini (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.init (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.isStyleInfo (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.locateCameraOnAnchor (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.locateCameraOnDecal (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.locateCameraToStyleInfoPreview (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.resetCustomizationCamera (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.currentMode (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.vEntity (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager — INHERITS → helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams._asdict (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams._make (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams._replace (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams.farDist (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams.farStart (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams.nearDist (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams.nearStart (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.hangar_cameras.c11n_hangar_camera_manager.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.activateCamera (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.cameraExists (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.moveCamera (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.setMinDist (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.switchToTank (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.tick (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.update (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem — INHERITS → CGF.System (Runtime class __bases__)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.buyItems (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.createCtx (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.fini (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCtx (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getItems (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getPaints (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getStyles (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.init (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.sellItem (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.destroy (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.init (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.inited (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.isPremium (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.space (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.spaceID (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.spacePath (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.applySetting (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.applySettings (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.clear (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.fini (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.getSetting (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.init (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.packSettings (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.isReady (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.options (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore — DECLARES_PROPERTY → gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.storages (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.c11n_hangar_camera_manager.TankPartIndexes — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.TankPartIndexes.getName (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.c11n_hangar_camera_manager.TankPartNames — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.TankPartNames — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.TankPartNames.getIdx (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.c11n_hangar_camera_manager.TimeDeltaMeter — DECLARES_METHOD → gui.hangar_cameras.c11n_hangar_camera_manager.TimeDeltaMeter.measureDeltaTime (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.TimeDeltaMeter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.c11n_hangar_camera_manager — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.hangar_cameras.c11n_hangar_camera_manager — IMPORTS → CGF (Runtime module namespace reference)
- gui.hangar_cameras.c11n_hangar_camera_manager — IMPORTS → Math (Runtime module namespace reference)
- gui.hangar_cameras.c11n_hangar_camera_manager — IMPORTS → copy (Runtime module namespace reference)
- gui.hangar_cameras.c11n_hangar_camera_manager — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.hangar_cameras.c11n_hangar_camera_manager — IMPORTS → math (Runtime module namespace reference)
- gui.hangar_cameras.c11n_hangar_camera_manager — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:38Z | runtime_introspection | Read-only REPL inventory: 189 symbols and 181 relationships.
