# AvatarInputHandler.DynamicCameras.kill_cam_camera runtime API

- Module: AvatarInputHandler.DynamicCameras.kill_cam_camera
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:06Z
- Symbols: 290
- Resources: 0

## Runtime symbols

### AvatarInputHandler.DynamicCameras.kill_cam_camera

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "ArcadeCamera", 
    "BattleReplay", 
    "BigWorld", 
    "Callable", 
    "CallbackPauseManager", 
    "DeathCamEvent", 
    "Enum", 
    "IBattleSessionProvider", 
    "IS_DEVELOPMENT", 
    "KillCamera", 
    "LOOK_AT_KILLER_DURATION", 
    "Math", 
    "MatrixAnimation", 
    "MinMax", 
    "PausedMomentInfo", 
    "StartCamDirection", 
    "Vector2", 
    "Vector3", 
    "_FINAL_SPIN_DEGREE", 
    "_FINISH_MOVE_DEGREE", 
    "_HIDE_BUSHES_DURING_TRAJECTORY", 
    "_KILLER_MARKER_DELAY", 
    "_LOOK_AT_KILLER_PITCH_OFFSET", 
    "_LOOK_AT_KILLER_TRANSITION", 
    "_LOOK_AT_KILLER_YAW_OFFSET", 
    "_MARKER_FADEOUT_DELAY", 
    "_MAX_DISTANCE_TO_PLAYER", 
    "_MAX_TIME_TO_PLAYER", 
    "_MIN_DISTANCE_TO_PLAYER", 
    "_MIN_TIME_TO_PLAYER", 
    "_PHASE_TRANSITION_DELAY", 
    "_QUICK_SPIN_DURATION", 
    "_RESUME_TIME_SPEED", 
    "_SPOTTED_TRAJECTORY_DELAY", 
    "_TRAJECTORY_TIME_FOLLOW_SETBACK", 
    "_UNSPOTTED_MARKER_DELAY", 
    "_WATER_COLLISION_MAX_DISTANCE", 
    "_boolFromString", 
    "_floatFromString", 
    "_logger", 
    "_registerLocalConstantWatcher", 
    "absolute_import", 
    "convertDegreeToRad", 
    "dependency", 
    "division", 
    "getCameraAsSettingsHolder", 
    "logging", 
    "math", 
    "math_utils", 
    "namedtuple"
  ]
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera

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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__applyNoiseImpulse

- Kind: method
- Signature: (self, noiseMagnitude)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calcAimMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calcAimOffset

- Kind: method
- Signature: (self, oscillationsZoomMultiplier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calcFocalPoint

- Kind: method
- Signature: (self, shotPoint, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calcRelativeDist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__changeZoomState

- Kind: method
- Signature: (self, eScrollDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__checkNewDistance

- Kind: method
- Signature: (self, newDistance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__getVehicleMProv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__hideCommanderCamHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__isSettingsEnabled

- Kind: method
- Signature: (self, settingsKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__keepCameraOrientation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setCameraAimPoint

- Kind: method
- Signature: (self, relativeToVehiclePosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setCameraPosition

- Kind: method
- Signature: (self, relativeToVehiclePosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setVehicleMProv

- Kind: method
- Signature: (self, vehicleMProv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setupCameraProviders

- Kind: method
- Signature: (self, vehicleMProv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setupCameraTransition

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__startInputInertiaTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__updateAdvancedCollision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__updateAngles

- Kind: method
- Signature: (self, dx, dy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__updateCollideAnimator

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__updateOscillators

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._cameraUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._createCamera

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._getFovRatio

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._getMouseSensitivitySettingKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._handleSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._makeCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._readBaseCfg

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._readUserCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._setDynamicCollisions

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._updateCameraSettings

- Kind: method
- Signature: (self, newDist)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._updateProperties

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._updateSettingsFromServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.aimingSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.angles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.applyDistantImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.applyImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.cloneState

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.enableDynamicCamera

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.focusOnPos

- Kind: method
- Signature: (self, preferredPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.getCameraDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.getPivotSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.getReasonsAffectCameraDirectly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.getTargetMProv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.inputInertiaTeleport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.isCamInTransition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.isCameraDynamic

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.isInArcadeZoomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.reinitMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.restartCameraTransition

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.setCameraDistance

- Kind: method
- Signature: (self, distance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.setPivotSettings

- Kind: method
- Signature: (self, heightAboveBase, focusRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.setToVehicleDirection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.setUserConfigValue

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.setYawPitch

- Kind: method
- Signature: (self, yaw, pitch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.shiftCamPos

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.vehicleMProv

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.writeUserPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Callable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackPauseManager__addDelayedCallback", 
    "_CallbackPauseManager__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "pauseCallbacks", 
    "resumeCallbacks", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager._CallbackPauseManager__addDelayedCallback

- Kind: method
- Signature: (self, delay, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "delay", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager._CallbackPauseManager__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.delayCallback

- Kind: method
- Signature: (self, delay, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "delay", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.pauseCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.resumeCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.DeathCamEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BEFORE_SIMULATION", 
    "DEATH_CAM_HIDDEN", 
    "DEATH_CAM_SPECTATOR_MODE", 
    "DEATH_CAM_STATE", 
    "EventType", 
    "SIMULATION_EXCL_FADES", 
    "SIMULATION_INCL_FADES", 
    "State"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider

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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 59, 
  "attribute_names": [
    "_KillCamera__adjustCameraDistance", 
    "_KillCamera__collisionLoop", 
    "_KillCamera__enableTreeHiding", 
    "_KillCamera__getCameraLength", 
    "_KillCamera__getPointAboveWater", 
    "_KillCamera__getPointBeforeCollision", 
    "_KillCamera__guiSessionProvider", 
    "_KillCamera__moveCameraTo", 
    "_KillCamera__onKillerVisionFinished", 
    "_KillCamera__pauseMove", 
    "_KillCamera__prepareMatrixWithTrajectoryPoints", 
    "_KillCamera__resumeMove", 
    "_KillCamera__setCameraSettings", 
    "_KillCamera__setCurrentState", 
    "_KillCamera__setCursorCollision", 
    "_KillCamera__setKillCamDistance", 
    "_KillCamera__setupCameraYawPitchBeforeSpin", 
    "_KillCamera__shouldHideBushes", 
    "_KillCamera__startPhaseOneSpotted", 
    "_KillCamera__startPhaseOneUnspotted", 
    "_KillCamera__startPhaseThreeSpotted", 
    "_KillCamera__startPhaseThreeUnspotted", 
    "_KillCamera__startPhaseTwoSpotted", 
    "_KillCamera__startPhaseTwoUnspotted", 
    "_KillCamera__startTransitionPhase", 
    "_KillCamera__transitionToSpottedFinish", 
    "_KillCamera__transitionToSpottedPhaseThree", 
    "_KillCamera__transitionToSpottedPhaseTwo", 
    "_KillCamera__transitionToUnspottedFinish", 
    "_KillCamera__transitionToUnspottedPhaseThree", 
    "_KillCamera__transitionToUnspottedPhaseTwo", 
    "_KillCamera__updateCameraSettingsOnPause", 
    "_createCamera", 
    "_getConfigsKey", 
    "_updateCameraSettings", 
    "_updateProperties", 
    "calculatePhaseDurations", 
    "calculateProperTravelTime", 
    "currentState", 
    "delayMgr", 
    "disable", 
    "enable", 
    "hasNonPiercedDamage", 
    "hasProjectilePierced", 
    "isCameraRotationInverted", 
    "isNonPenetratingExplosion", 
    "isSPG", 
    "playerHuskID", 
    "projectileTriNorm", 
    "resetCamera", 
    "setCameraToLookTowards", 
    "setCollisionsOnlyAtPos", 
    "setTestData", 
    "startKillerVision", 
    "startPlayerVision", 
    "stopActiveVision", 
    "trajectoryPoints", 
    "update", 
    "userInterruption"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
  ]
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__adjustCameraDistance

- Kind: method
- Signature: (self, distance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "distance"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 1019, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__collisionLoop

- Kind: method
- Signature: (self, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaceID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__enableTreeHiding

- Kind: method
- Signature: (self, isHidden)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isHidden"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__getCameraLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__getPointAboveWater

- Kind: method
- Signature: (self, position, cameraLength)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "position", 
      "cameraLength"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__getPointBeforeCollision

- Kind: method
- Signature: (self, position, cameraLength)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "position", 
      "cameraLength"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__moveCameraTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "sourceVehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__onKillerVisionFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__pauseMove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__prepareMatrixWithTrajectoryPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__resumeMove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__setCameraSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "targetMP", 
      "pivotSettings", 
      "cameraDistance", 
      "yawPitch"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__setCurrentState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__setCursorCollision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__setKillCamDistance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "distance", 
      "spgOffset", 
      "duration"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 995, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__setupCameraYawPitchBeforeSpin

- Kind: method
- Signature: (self, spinVector, isInverted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "spinVector", 
      "isInverted"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__shouldHideBushes

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseOneSpotted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseOneUnspotted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseThreeSpotted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseThreeUnspotted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseTwoSpotted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 839, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseTwoUnspotted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startTransitionPhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 1016, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToSpottedFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 902, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToSpottedPhaseThree

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToSpottedPhaseTwo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToUnspottedFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToUnspottedPhaseThree

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 795, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToUnspottedPhaseTwo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 777, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__updateCameraSettingsOnPause

- Kind: method
- Signature: (self, isPaused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPaused"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._createCamera

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._updateCameraSettings

- Kind: method
- Signature: (self, newDist)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newDist"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._updateProperties

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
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
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.calculatePhaseDurations

- Kind: method
- Signature: (self, isSpotted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSpotted"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.calculateProperTravelTime

- Kind: method
- Signature: (points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "points"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.currentState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.delayMgr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "vehicleMProv", 
      "preferredPos", 
      "closesDist", 
      "turretYaw", 
      "gunPitch", 
      "camTransitionParams", 
      "initialPivotSettings"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.hasNonPiercedDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.hasProjectilePierced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.isCameraRotationInverted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forInitialSpin"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.isNonPenetratingExplosion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.isSPG

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.playerHuskID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.projectileTriNorm

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.resetCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.setCameraToLookTowards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "sourceVehicleID", 
      "targetVehicleID", 
      "mode", 
      "firstPoint", 
      "lastPoint", 
      "isInstant", 
      "isInverted", 
      "originatesFromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "True", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.setCollisionsOnlyAtPos

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enable", 
      "cameraCollisionScaleMult"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "4.0"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.setTestData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "projectileData", 
      "isRicochet", 
      "isSPG", 
      "movementDuration"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.startKillerVision

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "killerVehicleID", 
      "playerVehicleID", 
      "isRicochet", 
      "projData", 
      "onEndingCallback"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.startPlayerVision

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "projData", 
      "onEndingCallback"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.stopActiveVision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.trajectoryPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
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
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 948, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.userInterruption

- Kind: method
- Signature: (self, isPaused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPaused"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.LOOK_AT_KILLER_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "keyframes", 
    "loop", 
    "time"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation.keyframes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation.loop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation.time

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MinMax(min, max)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "max", 
    "min"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MinMax object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MinMax object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax.max

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax.min

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PausedMomentInfo(cameraMatrix, keyframes, elapsedTime, keyFramesTime, yaw, pitch, distance, heightAboveBase, focusRadius)

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cameraMatrix", 
    "distance", 
    "elapsedTime", 
    "focusRadius", 
    "heightAboveBase", 
    "keyFramesTime", 
    "keyframes", 
    "pitch", 
    "yaw"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PausedMomentInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PausedMomentInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo", 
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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.cameraMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.distance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.elapsedTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.focusRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.heightAboveBase

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.keyFramesTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.keyframes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.StartCamDirection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AWAY_FROM_TARGET", 
    "TOWARDS_TARGET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector2) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector2) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector2) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector2) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector2) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector2, arg0: float) -> Vector2\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector2, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector2, arg0: Vector2) -> bool\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector2) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera._FINAL_SPIN_DEGREE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera._FINISH_MOVE_DEGREE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera._HIDE_BUSHES_DURING_TRAJECTORY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera._KILLER_MARKER_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera._LOOK_AT_KILLER_PITCH_OFFSET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera._LOOK_AT_KILLER_TRANSITION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera._LOOK_AT_KILLER_YAW_OFFSET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera._MARKER_FADEOUT_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera._MAX_DISTANCE_TO_PLAYER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera._MAX_TIME_TO_PLAYER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera._MIN_DISTANCE_TO_PLAYER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera._MIN_TIME_TO_PLAYER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera._PHASE_TRANSITION_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera._QUICK_SPIN_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera._RESUME_TIME_SPEED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera._SPOTTED_TRAJECTORY_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera._TRAJECTORY_TIME_FOLLOW_SETBACK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera._UNSPOTTED_MARKER_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera._WATER_COLLISION_MAX_DISTANCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera._boolFromString

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera._floatFromString

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera._logger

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

### AvatarInputHandler.DynamicCameras.kill_cam_camera._registerLocalConstantWatcher

- Kind: function
- Signature: (constants, name, convert)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "constants", 
      "name", 
      "convert"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.convertDegreeToRad

- Kind: function
- Signature: (angleDegree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "angleDegree"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 1027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.getCameraAsSettingsHolder

- Kind: function
- Signature: (settingsDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "settingsDataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.kill_cam_camera.namedtuple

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__applyNoiseImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calcAimMatrix (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calcAimOffset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calcFocalPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calcRelativeDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__changeZoomState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__checkNewDistance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__getVehicleMProv (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__hideCommanderCamHint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__isSettingsEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__keepCameraOrientation (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setCameraAimPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setCameraPosition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setVehicleMProv (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setupCameraProviders (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setupCameraTransition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__startInputInertiaTransition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__updateAdvancedCollision (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__updateAngles (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__updateCollideAnimator (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__updateOscillators (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._createCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._getFovRatio (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._setDynamicCollisions (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._updateCameraSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._updateProperties (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.cloneState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.enableDynamicCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.getCameraDistance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.getPivotSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.getTargetMProv (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.inputInertiaTeleport (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.isCameraDynamic (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.isInArcadeZoomState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.reinitMatrix (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.reload (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.restartCameraTransition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.setCameraDistance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.setPivotSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.setToVehicleDirection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.setYawPitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.shiftCamPos (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.angles (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.camera (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.isCamInTransition (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.vehicleMProv (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — INHERITS → AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera — INHERITS → helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Callable — INHERITS → _abcoll.Callable (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager._CallbackPauseManager__addDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager._CallbackPauseManager__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.delayCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.pauseCallbacks (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.resumeCallbacks (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.stopCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.DeathCamEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Enum — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Enum._convert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__adjustCameraDistance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__collisionLoop (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__enableTreeHiding (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__getCameraLength (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__getPointAboveWater (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__getPointBeforeCollision (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__moveCameraTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__onKillerVisionFinished (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__pauseMove (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__prepareMatrixWithTrajectoryPoints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__resumeMove (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__setCameraSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__setCurrentState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__setCursorCollision (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__setKillCamDistance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__setupCameraYawPitchBeforeSpin (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__shouldHideBushes (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseOneSpotted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseOneUnspotted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseThreeSpotted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseThreeUnspotted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseTwoSpotted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseTwoUnspotted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startTransitionPhase (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToSpottedFinish (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToSpottedPhaseThree (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToSpottedPhaseTwo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToUnspottedFinish (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToUnspottedPhaseThree (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToUnspottedPhaseTwo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__updateCameraSettingsOnPause (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._createCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._updateCameraSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._updateProperties (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.calculatePhaseDurations (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.calculateProperTravelTime (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.isCameraRotationInverted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.resetCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.setCameraToLookTowards (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.setCollisionsOnlyAtPos (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.setTestData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.startKillerVision (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.startPlayerVision (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.stopActiveVision (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.userInterruption (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.currentState (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.delayMgr (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.hasNonPiercedDamage (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.hasProjectilePierced (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.isNonPenetratingExplosion (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.isSPG (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.playerHuskID (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.projectileTriNorm (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.trajectoryPoints (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera — INHERITS → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation.keyframes (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation.loop (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation.time (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax._asdict (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax._make (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax._replace (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax.max (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax.min (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax — INHERITS → __builtin__.tuple (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo._asdict (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo._make (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo._replace (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.cameraMatrix (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.distance (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.elapsedTime (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.focusRadius (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.heightAboveBase (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.keyFramesTime (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.keyframes (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.StartCamDirection — INHERITS → enum.Enum (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.isFinite (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.isFinite (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.isZero (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.z (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.DynamicCameras.kill_cam_camera — IMPORTS → BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.kill_cam_camera — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.kill_cam_camera — IMPORTS → Math (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.kill_cam_camera — IMPORTS → helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.kill_cam_camera — IMPORTS → logging (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.kill_cam_camera — IMPORTS → math (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.kill_cam_camera — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:06Z | runtime_introspection | Read-only REPL inventory: 290 symbols and 272 relationships.
