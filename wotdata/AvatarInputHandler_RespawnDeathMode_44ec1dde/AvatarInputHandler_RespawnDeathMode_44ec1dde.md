# AvatarInputHandler.RespawnDeathMode runtime API

- Module: AvatarInputHandler.RespawnDeathMode
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:18Z
- Symbols: 158
- Resources: 0

## Runtime symbols

### AvatarInputHandler.RespawnDeathMode

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ArcadeCamera", 
    "BattleReplay", 
    "BigWorld", 
    "GUI", 
    "IBattleSessionProvider", 
    "IControlMode", 
    "RespawnDeathMode", 
    "SoundGroups", 
    "absolute_import", 
    "aih_global_binding", 
    "clamp", 
    "dependency", 
    "weakref"
  ]
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 86, 
  "attribute_names": [
    "REASONS_AFFECT_CAMERA_DIRECTLY", 
    "_ArcadeCamera__adjustMinDistForShotPointCalc", 
    "_ArcadeCamera__applyNoiseImpulse", 
    "_ArcadeCamera__calcAimMatrix", 
    "_ArcadeCamera__calcAimOffset", 
    "_ArcadeCamera__calcCurOscillatorAcceleration", 
    "_ArcadeCamera__calcFocalPoint", 
    "_ArcadeCamera__calcRelativeDist", 
    "_ArcadeCamera__calculateInputInertiaMinMax", 
    "_ArcadeCamera__changeZoomState", 
    "_ArcadeCamera__checkNewDistance", 
    "_ArcadeCamera__compareCurrStateSettingsKey", 
    "_ArcadeCamera__getAbsoluteDistRange", 
    "_ArcadeCamera__getVehicleMProv", 
    "_ArcadeCamera__hideCommanderCamHint", 
    "_ArcadeCamera__isSettingsEnabled", 
    "_ArcadeCamera__keepCameraOrientation", 
    "_ArcadeCamera__onRecreateDevice", 
    "_ArcadeCamera__setCamera", 
    "_ArcadeCamera__setCameraAimPoint", 
    "_ArcadeCamera__setCameraPosition", 
    "_ArcadeCamera__setVehicleMProv", 
    "_ArcadeCamera__settingsCache", 
    "_ArcadeCamera__setupCameraProviders", 
    "_ArcadeCamera__setupCameraTransition", 
    "_ArcadeCamera__startInputInertiaTransition", 
    "_ArcadeCamera__update", 
    "_ArcadeCamera__updateAdvancedCollision", 
    "_ArcadeCamera__updateAngles", 
    "_ArcadeCamera__updateCollideAnimator", 
    "_ArcadeCamera__updateLodBiasForTanks", 
    "_ArcadeCamera__updateOscillators", 
    "_DEFAULT_MAX_ACCELERATION_DURATION", 
    "_DYNAMIC_ENABLED", 
    "_FILTER_LENGTH", 
    "_FOCAL_POINT_CHANGE_SPEED", 
    "_FOCAL_POINT_MIN_DIFF", 
    "_MIN_REL_SPEED_ACC_SMOOTHING", 
    "_aimOffset", 
    "_cameraUpdate", 
    "_createCamera", 
    "_getConfigsKey", 
    "_getFovRatio", 
    "_getMouseSensitivitySettingKey", 
    "_handleSettingsChange", 
    "_makeCfg", 
    "_readBaseCfg", 
    "_readConfigs", 
    "_readUserCfg", 
    "_setDynamicCollisions", 
    "_updateCameraSettings", 
    "_updateProperties", 
    "_updateSettingsFromServer", 
    "aimingSystem", 
    "angles", 
    "applyDistantImpulse", 
    "applyImpulse", 
    "camera", 
    "cloneState", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableDynamicCamera", 
    "focusOnPos", 
    "getCameraDistance", 
    "getPivotSettings", 
    "getReasonsAffectCameraDirectly", 
    "getTargetMProv", 
    "handleKeyEvent", 
    "inputInertiaTeleport", 
    "isCamInTransition", 
    "isCameraDynamic", 
    "isInArcadeZoomState", 
    "reinitMatrix", 
    "reload", 
    "restartCameraTransition", 
    "setCameraDistance", 
    "setPivotSettings", 
    "setToVehicleDirection", 
    "setUserConfigValue", 
    "setYawPitch", 
    "shiftCamPos", 
    "update", 
    "vehicleMProv", 
    "writeUserPreferences"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.CameraWithSettings", 
    "helpers.CallbackDelayer.CallbackDelayer", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__applyNoiseImpulse

- Kind: method
- Signature: (self, noiseMagnitude)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "noiseMagnitude"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcAimMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcAimOffset

- Kind: method
- Signature: (self, oscillationsZoomMultiplier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "oscillationsZoomMultiplier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deltaTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcFocalPoint

- Kind: method
- Signature: (self, shotPoint, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shotPoint", 
      "deltaTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcRelativeDist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__changeZoomState

- Kind: method
- Signature: (self, eScrollDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eScrollDirection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__checkNewDistance

- Kind: method
- Signature: (self, newDistance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newDistance"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 851, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__getVehicleMProv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__hideCommanderCamHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__isSettingsEnabled

- Kind: method
- Signature: (self, settingsKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settingsKey"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__keepCameraOrientation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "distanceFromFocus"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setCameraAimPoint

- Kind: method
- Signature: (self, relativeToVehiclePosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "relativeToVehiclePosition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setCameraPosition

- Kind: method
- Signature: (self, relativeToVehiclePosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "relativeToVehiclePosition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setVehicleMProv

- Kind: method
- Signature: (self, vehicleMProv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleMProv"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setupCameraProviders

- Kind: method
- Signature: (self, vehicleMProv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleMProv"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setupCameraTransition

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "duration"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__startInputInertiaTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "prevPos", 
      "duration", 
      "easing"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0.5", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz", 
      "rotateMode", 
      "zoomMode"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateAdvancedCollision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 989, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateAngles

- Kind: method
- Signature: (self, dx, dy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dx", 
      "dy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateCollideAnimator

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deltaTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateOscillators

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deltaTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._cameraUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._createCamera

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._getFovRatio

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._getMouseSensitivitySettingKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._handleSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._makeCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._readBaseCfg

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._readUserCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._setDynamicCollisions

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._updateCameraSettings

- Kind: method
- Signature: (self, newDist)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newDist"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._updateProperties

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._updateSettingsFromServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.aimingSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.angles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.applyDistantImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "impulseValue", 
      "reason"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.applyImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "impulse", 
      "reason"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.cloneState

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "onChangeControlMode", 
      "postmortemMode", 
      "smartPointCalculator"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "preferredPos", 
      "closesDist", 
      "postmortemParams", 
      "turretYaw", 
      "gunPitch", 
      "camTransitionParams", 
      "initialVehicleMatrix", 
      "arcadeState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False", 
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.enableDynamicCamera

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.focusOnPos

- Kind: method
- Signature: (self, preferredPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "preferredPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getCameraDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getPivotSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getReasonsAffectCameraDirectly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getTargetMProv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.inputInertiaTeleport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.isCamInTransition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.isCameraDynamic

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.isInArcadeZoomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.reinitMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.restartCameraTransition

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "duration"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setCameraDistance

- Kind: method
- Signature: (self, distance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "distance"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setPivotSettings

- Kind: method
- Signature: (self, heightAboveBase, focusRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "heightAboveBase", 
      "focusRadius"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setToVehicleDirection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setUserConfigValue

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setYawPitch

- Kind: method
- Signature: (self, yaw, pitch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "yaw", 
      "pitch"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.shiftCamPos

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz", 
      "rotateMode", 
      "zoomMode", 
      "updatedByKeyboard"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True", 
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.vehicleMProv

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.writeUserPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "alwaysReceiveKeyEvents", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableSwitchAutorotationMode", 
    "getAimingMode", 
    "getDesiredShotPoint", 
    "getPreferredAutorotationMode", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isManualBind", 
    "isSelfVehicle", 
    "onAutorotationChanged", 
    "onMinimapClicked", 
    "onRecreateDevice", 
    "onSwitchViewpoint", 
    "prerequisites", 
    "resetAimingMode", 
    "resetGunMarkers", 
    "selectPlayer", 
    "selectViewPoint", 
    "setAimingMode", 
    "setForcedGuiControlMode", 
    "setGUIVisible", 
    "setGunMarkerFlag", 
    "setObservedVehicle", 
    "updateGunMarker", 
    "updateShootingStatus", 
    "updateTargetedEnemiesForGuns", 
    "updateTrajectory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.alwaysReceiveKeyEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDown"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.enableSwitchAutorotationMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "triggeredByKey"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.getAimingMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ignoreAimingMode"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.getPreferredAutorotationMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.isManualBind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.isSelfVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.onAutorotationChanged

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.onMinimapClicked

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "worldPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.onSwitchViewpoint

- Kind: method
- Signature: (self, vehicleID, cameraPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "cameraPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.resetAimingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.resetGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.selectPlayer

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.selectViewPoint

- Kind: method
- Signature: (self, pointID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pointID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.setAimingMode

- Kind: method
- Signature: (self, enable, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enable", 
      "mode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.setForcedGuiControlMode

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.setGunMarkerFlag

- Kind: method
- Signature: (self, positive, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "positive", 
      "bit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.setObservedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.updateGunMarker

- Kind: method
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "markerType", 
      "gunMarkerInfo", 
      "supportMarkersInfo", 
      "relaxTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.updateShootingStatus

- Kind: method
- Signature: (self, canShoot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "canShoot"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.updateTargetedEnemiesForGuns

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.updateTrajectory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_RespawnDeathMode__aimOffset", 
    "aimingMode", 
    "camera", 
    "create", 
    "curVehicleID", 
    "destroy", 
    "disable", 
    "enable", 
    "guiSessionProvider", 
    "handleMouseEvent", 
    "isEnabled"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode"
  ]
}

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.aimingMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode"
}

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode"
}

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/RespawnDeathMode.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.curVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode"
}

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/RespawnDeathMode.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/RespawnDeathMode.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/RespawnDeathMode.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/RespawnDeathMode.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode"
}

### AvatarInputHandler.RespawnDeathMode.clamp

- Kind: function
- Signature: (minVal, maxVal, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "minVal", 
      "maxVal", 
      "val"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/math_utils.py", 
    "first_line": 50, 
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

- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__applyNoiseImpulse (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcAimMatrix (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcAimOffset (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcFocalPoint (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcRelativeDist (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__changeZoomState (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__checkNewDistance (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__getVehicleMProv (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__hideCommanderCamHint (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__isSettingsEnabled (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__keepCameraOrientation (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setCamera (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setCameraAimPoint (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setCameraPosition (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setVehicleMProv (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setupCameraProviders (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setupCameraTransition (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__startInputInertiaTransition (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__update (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateAdvancedCollision (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateAngles (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateCollideAnimator (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateOscillators (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._createCamera (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._getFovRatio (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._setDynamicCollisions (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._updateCameraSettings (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._updateProperties (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.cloneState (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.create (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.disable (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.enable (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.enableDynamicCamera (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getCameraDistance (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getPivotSettings (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getTargetMProv (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.inputInertiaTeleport (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.isCameraDynamic (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.isInArcadeZoomState (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.reinitMatrix (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.reload (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.restartCameraTransition (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setCameraDistance (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setPivotSettings (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setToVehicleDirection (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setYawPitch (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.shiftCamPos (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.update (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.angles (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.camera (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.isCamInTransition (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.vehicleMProv (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — INHERITS → AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — INHERITS → helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.create (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.enableSwitchAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.getAimingMode (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.getPreferredAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.isManualBind (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.isSelfVehicle (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.onAutorotationChanged (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.onMinimapClicked (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.onSwitchViewpoint (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.prerequisites (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.resetAimingMode (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.resetGunMarkers (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.selectPlayer (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.selectViewPoint (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.setAimingMode (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.setGunMarkerFlag (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.setObservedVehicle (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.updateGunMarker (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.updateShootingStatus (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.updateTrajectory (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.create (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.destroy (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.disable (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.enable (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.aimingMode (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.camera (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.curVehicleID (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.isEnabled (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode — INHERITS → AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.RespawnDeathMode — IMPORTS → AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- AvatarInputHandler.RespawnDeathMode — IMPORTS → BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.RespawnDeathMode — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.RespawnDeathMode — IMPORTS → GUI (Runtime module namespace reference)
- AvatarInputHandler.RespawnDeathMode — IMPORTS → SoundGroups (Runtime module namespace reference)
- AvatarInputHandler.RespawnDeathMode — IMPORTS → helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.RespawnDeathMode — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:18Z | runtime_introspection | Read-only REPL inventory: 158 symbols and 165 relationships.
