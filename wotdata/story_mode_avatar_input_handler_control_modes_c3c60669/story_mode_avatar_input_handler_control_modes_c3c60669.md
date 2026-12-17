# story_mode.avatar_input_handler.control_modes runtime API

- Module: story_mode.avatar_input_handler.control_modes
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:54Z
- Symbols: 468
- Resources: 0

## Runtime symbols

### story_mode.avatar_input_handler.control_modes

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "AIMING_MODE", 
    "AracdeMinefieldControleMode", 
    "ArcadeCamera", 
    "ArcadeControlMode", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "CommandMapping", 
    "GUI", 
    "IBattleSessionProvider", 
    "IControlMode", 
    "IStoryModeController", 
    "Keys", 
    "LockTargetDisabler", 
    "MapCaseControlMode", 
    "Math", 
    "OnboardingArcadeControlMode", 
    "OnboardingSniperControlMode", 
    "RECON_ABILITY", 
    "SMEntityViewMode", 
    "SMStrategicCamera", 
    "SMStrategicMapCaseControlMode", 
    "STAGES", 
    "SniperControlMode", 
    "SoundGroups", 
    "StoryModeArcadeCamera", 
    "StoryModeArcadeControlMode", 
    "StoryModeArcadeControlModeStartCamera", 
    "StoryModeArcadeMinefieldControlMode", 
    "StoryModeSniperControlMode", 
    "StrategicCamera", 
    "VEHICLE_BUNKER_TURRET_TAG", 
    "Vehicle", 
    "absolute_import", 
    "aih_global_binding", 
    "dependency", 
    "division", 
    "math", 
    "math_utils", 
    "observers", 
    "settings_constants", 
    "targetIsBunker", 
    "typing", 
    "vehicles"
  ]
}

### story_mode.avatar_input_handler.control_modes.AIMING_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "SHOOTING", 
    "TARGET_LOCK", 
    "USER_DISABLED"
  ], 
  "bases": []
}

### story_mode.avatar_input_handler.control_modes.AracdeMinefieldControleMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "MODE_NAME", 
    "_createCamera"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode"
  ]
}

### story_mode.avatar_input_handler.control_modes.AracdeMinefieldControleMode._createCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.AracdeMinefieldControleMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "config", 
      "offset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:Math.Vector2>"
    ], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.ArcadeCamera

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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__applyNoiseImpulse

- Kind: method
- Signature: (self, noiseMagnitude)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calcAimMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calcAimOffset

- Kind: method
- Signature: (self, oscillationsZoomMultiplier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calcFocalPoint

- Kind: method
- Signature: (self, shotPoint, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calcRelativeDist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__changeZoomState

- Kind: method
- Signature: (self, eScrollDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__checkNewDistance

- Kind: method
- Signature: (self, newDistance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__getVehicleMProv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__hideCommanderCamHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__isSettingsEnabled

- Kind: method
- Signature: (self, settingsKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__keepCameraOrientation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setCameraAimPoint

- Kind: method
- Signature: (self, relativeToVehiclePosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setCameraPosition

- Kind: method
- Signature: (self, relativeToVehiclePosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setVehicleMProv

- Kind: method
- Signature: (self, vehicleMProv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setupCameraProviders

- Kind: method
- Signature: (self, vehicleMProv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setupCameraTransition

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__startInputInertiaTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__updateAdvancedCollision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__updateAngles

- Kind: method
- Signature: (self, dx, dy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__updateCollideAnimator

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__updateOscillators

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._cameraUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._createCamera

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._getFovRatio

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._getMouseSensitivitySettingKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._handleSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._makeCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._readBaseCfg

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._readUserCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._setDynamicCollisions

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._updateCameraSettings

- Kind: method
- Signature: (self, newDist)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._updateProperties

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._updateSettingsFromServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.aimingSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.angles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.applyDistantImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.applyImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.cloneState

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.enableDynamicCamera

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.focusOnPos

- Kind: method
- Signature: (self, preferredPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.getCameraDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.getPivotSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.getReasonsAffectCameraDirectly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.getTargetMProv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.inputInertiaTeleport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.isCamInTransition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.isCameraDynamic

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.isInArcadeZoomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.reinitMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.restartCameraTransition

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.setCameraDistance

- Kind: method
- Signature: (self, distance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.setPivotSettings

- Kind: method
- Signature: (self, heightAboveBase, focusRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.setToVehicleDirection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.setUserConfigValue

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.setYawPitch

- Kind: method
- Signature: (self, yaw, pitch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.shiftCamPos

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.vehicleMProv

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.writeUserPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera", 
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

### story_mode.avatar_input_handler.control_modes.ArcadeControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ArcadeControlMode__activateAlternateMode", 
    "_ArcadeControlMode__getSpgAlternativeMode", 
    "_ArcadeControlMode__multiGunCollisions", 
    "_ArcadeControlMode__settingsCore", 
    "_setupCamera", 
    "alwaysReceiveKeyEvents", 
    "create", 
    "destroy", 
    "enable", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "onChangeControlModeByScroll", 
    "onMinimapClicked", 
    "postmortemCamParams", 
    "setForcedGuiControlMode", 
    "updateTargetedEnemiesForGuns"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes._GunControlMode"
  ]
}

### story_mode.avatar_input_handler.control_modes.ArcadeControlMode._ArcadeControlMode__activateAlternateMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pos", 
      "bByScroll"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.ArcadeControlMode._ArcadeControlMode__getSpgAlternativeMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.ArcadeControlMode._setupCamera

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.ArcadeControlMode.alwaysReceiveKeyEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeControlMode", 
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
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.ArcadeControlMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.ArcadeControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.ArcadeControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### story_mode.avatar_input_handler.control_modes.ArcadeControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeControlMode", 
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
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.ArcadeControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeControlMode", 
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
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.ArcadeControlMode.onChangeControlModeByScroll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.ArcadeControlMode.onMinimapClicked

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "worldPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.ArcadeControlMode.postmortemCamParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeControlMode"
}

### story_mode.avatar_input_handler.control_modes.ArcadeControlMode.setForcedGuiControlMode

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.ArcadeControlMode.updateTargetedEnemiesForGuns

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider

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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode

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

### story_mode.avatar_input_handler.control_modes.IControlMode.alwaysReceiveKeyEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.enableSwitchAutorotationMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.getAimingMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.getPreferredAutorotationMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.isManualBind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.isSelfVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.onAutorotationChanged

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.onMinimapClicked

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.onSwitchViewpoint

- Kind: method
- Signature: (self, vehicleID, cameraPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.resetAimingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.resetGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.selectPlayer

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.selectViewPoint

- Kind: method
- Signature: (self, pointID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.setAimingMode

- Kind: method
- Signature: (self, enable, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.setForcedGuiControlMode

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.setGunMarkerFlag

- Kind: method
- Signature: (self, positive, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.setObservedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.updateGunMarker

- Kind: method
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.updateShootingStatus

- Kind: method
- Signature: (self, canShoot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.updateTargetedEnemiesForGuns

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IControlMode.updateTrajectory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode", 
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

### story_mode.avatar_input_handler.control_modes.IStoryModeController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "awardShown", 
    "chooseSelectedMissionId", 
    "exitQueue", 
    "filterMissions", 
    "getFirstMission", 
    "getNextMission", 
    "goToBattle", 
    "goToHangar", 
    "goToQueue", 
    "isAnyTaskNotCompleted", 
    "isEnabled", 
    "isEventEntryPointVisible", 
    "isEventMissionSuitable", 
    "isFirstTaskNotCompleted", 
    "isInPrb", 
    "isMissionCompleted", 
    "isMissionLocked", 
    "isMissionTaskCompleted", 
    "isNewNeededForNewbies", 
    "isNewbieGuidanceNeeded", 
    "isOnboarding", 
    "isQuittingBattle", 
    "isSelectedMissionLocked", 
    "isSelectedMissionOnboarding", 
    "isShowActiveModeState", 
    "missions", 
    "needToShowAward", 
    "newMissionIdForNewbies", 
    "onMissionsConfigUpdated", 
    "onOutroVideoComplete", 
    "onSettingsUpdated", 
    "onSyncDataUpdated", 
    "popMissionProgressDiff", 
    "popWaitingToBeShownAwardData", 
    "quitBattle", 
    "selectedMissionId", 
    "setNewForNewbiesSeen", 
    "settings", 
    "startBattleMusic", 
    "startMusic", 
    "stopBattleMusic", 
    "stopMusic", 
    "storyModeInfoPageKey", 
    "switchPrb"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.awardShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.chooseSelectedMissionId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.exitQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.filterMissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.getFirstMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.getNextMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.goToBattle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.goToHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guiCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.goToQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.isAnyTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.isEventEntryPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.isEventMissionSuitable

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.isFirstTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.isInPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.isMissionCompleted

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.isMissionLocked

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.isMissionTaskCompleted

- Kind: method
- Signature: (self, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "missionId", 
      "taskId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.isNewNeededForNewbies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.isNewbieGuidanceNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.isOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController"
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.isQuittingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController"
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.isSelectedMissionLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.isSelectedMissionOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController"
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.isShowActiveModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController"
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.needToShowAward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController"
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.newMissionIdForNewbies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController"
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.onOutroVideoComplete

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.popMissionProgressDiff

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.popWaitingToBeShownAwardData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.quitBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.selectedMissionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController"
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.setNewForNewbiesSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController"
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.startBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.startMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.stopBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.stopMusic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceStop"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.storyModeInfoPageKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController"
}

### story_mode.avatar_input_handler.control_modes.IStoryModeController.switchPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.LockTargetDisabler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_isLockTargetDisabled", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode"
  ]
}

### story_mode.avatar_input_handler.control_modes.LockTargetDisabler._isLockTargetDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.LockTargetDisabler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.LockTargetDisabler.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.LockTargetDisabler", 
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
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.MapCaseControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "MODE_NAME", 
    "_createCamera", 
    "_getCameraDesiredShotPoint", 
    "_getPreferedPositionOnQuit", 
    "_initCamera"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
  ]
}

### story_mode.avatar_input_handler.control_modes.MapCaseControlMode._createCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.MapCaseControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "config", 
      "offset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:Math.Vector2>"
    ], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 1170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.MapCaseControlMode._getCameraDesiredShotPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.MapCaseControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 1178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.MapCaseControlMode._getPreferedPositionOnQuit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.MapCaseControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.MapCaseControlMode._initCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.MapCaseControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_isLockTargetDisabled", 
    "_storyModeCtrl", 
    "handleKeyEvent", 
    "isWinMessageShown", 
    "onChangeControlModeByScroll"
  ], 
  "bases": [
    "story_mode.avatar_input_handler.control_modes.LockTargetDisabler", 
    "story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera"
  ]
}

### story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode._isLockTargetDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode", 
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
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode.isWinMessageShown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode"
}

### story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode.onChangeControlModeByScroll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.OnboardingSniperControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_isLockTargetDisabled", 
    "_storyModeCtrl"
  ], 
  "bases": [
    "story_mode.avatar_input_handler.control_modes.LockTargetDisabler", 
    "AvatarInputHandler.control_modes.SniperControlMode"
  ]
}

### story_mode.avatar_input_handler.control_modes.OnboardingSniperControlMode._isLockTargetDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.OnboardingSniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.RECON_ABILITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.avatar_input_handler.control_modes.SMEntityViewMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_MOVE_CMDS", 
    "_aimOffset", 
    "_guiSessionProvider", 
    "_showMessage", 
    "camera", 
    "create", 
    "curVehicleID", 
    "destroy", 
    "disable", 
    "enable", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isEnabled", 
    "isSelfVehicle"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode"
  ]
}

### story_mode.avatar_input_handler.control_modes.SMEntityViewMode._showMessage

- Kind: method
- Signature: (self, msgName, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SMEntityViewMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "msgName", 
      "args"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SMEntityViewMode.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.SMEntityViewMode"
}

### story_mode.avatar_input_handler.control_modes.SMEntityViewMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SMEntityViewMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SMEntityViewMode.curVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.SMEntityViewMode"
}

### story_mode.avatar_input_handler.control_modes.SMEntityViewMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SMEntityViewMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SMEntityViewMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SMEntityViewMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SMEntityViewMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SMEntityViewMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### story_mode.avatar_input_handler.control_modes.SMEntityViewMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SMEntityViewMode", 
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
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SMEntityViewMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SMEntityViewMode", 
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
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SMEntityViewMode.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SMEntityViewMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SMEntityViewMode.isSelfVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SMEntityViewMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SMStrategicCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_TICK_TIME", 
    "_getConfigsKey", 
    "_getPlayerPosition", 
    "_tick", 
    "disable", 
    "enable", 
    "update"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
  ]
}

### story_mode.avatar_input_handler.control_modes.SMStrategicCamera._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SMStrategicCamera", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SMStrategicCamera._getPlayerPosition

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SMStrategicCamera", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SMStrategicCamera._tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SMStrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SMStrategicCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SMStrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SMStrategicCamera.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SMStrategicCamera", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "targetPos", 
      "saveDist", 
      "switchToPos", 
      "switchToPlace"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SMStrategicCamera.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SMStrategicCamera", 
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
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SMStrategicMapCaseControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MODE_NAME", 
    "_createCamera", 
    "enable"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.MapCaseControlMode"
  ]
}

### story_mode.avatar_input_handler.control_modes.SMStrategicMapCaseControlMode._createCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SMStrategicMapCaseControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "config", 
      "offset"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "<default:Math.Vector2>"
    ], 
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SMStrategicMapCaseControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SMStrategicMapCaseControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### story_mode.avatar_input_handler.control_modes.STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ACTIVATING", 
    "DEACTIVATING", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.EQUIPMENT_STAGES", 
    "constants_utils.ConstInjector"
  ]
}

### story_mode.avatar_input_handler.control_modes.SniperControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BinocularsModeDesc", 
    "_BINOCULARS_MODE_SUFFIX", 
    "_LENS_EFFECTS_ENABLED", 
    "_SniperControlMode__guiSessionProvider", 
    "_SniperControlMode__isFullStabilizationRequired", 
    "_SniperControlMode__onDescriptorDevicesChanged", 
    "_SniperControlMode__setupBinoculars", 
    "_setupCamera", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableLensEffects", 
    "enableSwitchAutorotationMode", 
    "getPreferredAutorotationMode", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "onAutorotationChanged", 
    "onChangeControlModeByScroll", 
    "onRecreateDevice", 
    "onSiegeStateChanged", 
    "recreateCamera", 
    "setForcedGuiControlMode", 
    "setObservedVehicle"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes._GunControlMode"
  ]
}

### story_mode.avatar_input_handler.control_modes.SniperControlMode._SniperControlMode__isFullStabilizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SniperControlMode._SniperControlMode__onDescriptorDevicesChanged

- Kind: method
- Signature: (self, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevices"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SniperControlMode._SniperControlMode__setupBinoculars

- Kind: method
- Signature: (self, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevices"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SniperControlMode._setupCamera

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SniperControlMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SniperControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SniperControlMode.disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDestroy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SniperControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### story_mode.avatar_input_handler.control_modes.SniperControlMode.enableLensEffects

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SniperControlMode.enableSwitchAutorotationMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SniperControlMode", 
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
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SniperControlMode.getPreferredAutorotationMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SniperControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SniperControlMode", 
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
    "first_line": 1431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SniperControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SniperControlMode", 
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
    "first_line": 1504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SniperControlMode.onAutorotationChanged

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SniperControlMode.onChangeControlModeByScroll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "switchToClosestDist"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SniperControlMode.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SniperControlMode.onSiegeStateChanged

- Kind: method
- Signature: (self, _, newState, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "newState", 
      "__"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SniperControlMode.recreateCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SniperControlMode.setForcedGuiControlMode

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.SniperControlMode.setObservedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StoryModeArcadeCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_START_ANGLE", 
    "_START_DISTANCE", 
    "create"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
  ]
}

### story_mode.avatar_input_handler.control_modes.StoryModeArcadeCamera.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StoryModeArcadeCamera", 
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
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_isLockTargetDisabled"
  ], 
  "bases": [
    "story_mode.avatar_input_handler.control_modes.LockTargetDisabler", 
    "story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera"
  ]
}

### story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlMode._isLockTargetDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_setupCamera"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.ArcadeControlMode"
  ]
}

### story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera._setupCamera

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StoryModeArcadeMinefieldControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.AracdeMinefieldControleMode"
  ]
}

### story_mode.avatar_input_handler.control_modes.StoryModeSniperControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_isLockTargetDisabled"
  ], 
  "bases": [
    "story_mode.avatar_input_handler.control_modes.LockTargetDisabler", 
    "AvatarInputHandler.control_modes.SniperControlMode"
  ]
}

### story_mode.avatar_input_handler.control_modes.StoryModeSniperControlMode._isLockTargetDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StoryModeSniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "ABSOLUTE_VERTICAL_FOV", 
    "_DYNAMIC_ENABLED", 
    "_SMOOTHING_PIVOT_DELTA_FACTOR", 
    "_StrategicCamera__aimOffset", 
    "_StrategicCamera__applyNoiseImpulse", 
    "_StrategicCamera__calcAimOffset", 
    "_StrategicCamera__calcSmoothingPivotDelta", 
    "_StrategicCamera__cameraUpdate", 
    "_StrategicCamera__enableSwitchers", 
    "_StrategicCamera__getActiveDistRangeForArena", 
    "_StrategicCamera__getCameraAcceleration", 
    "_StrategicCamera__getCameraScrollMultiplier", 
    "_StrategicCamera__getDistRange", 
    "_StrategicCamera__getPivotPosition", 
    "_StrategicCamera__getTransitionCamDist", 
    "_StrategicCamera__readDynamicDistRangeData", 
    "_StrategicCamera__updateCameraYaw", 
    "_StrategicCamera__updateOscillator", 
    "_getConfigsKey", 
    "_getMouseSensitivitySettingKey", 
    "_handleSettingsChange", 
    "_makeCfg", 
    "_readBaseCfg", 
    "_readConfigs", 
    "_readUserCfg", 
    "_updateSettingsFromServer", 
    "aimingSystem", 
    "applyDistantImpulse", 
    "applyImpulse", 
    "calcVisibleAreaRatio", 
    "camera", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableDynamicCamera", 
    "getCamDistRange", 
    "getCamTransitionDist", 
    "getCurSense", 
    "getCurrentCamDist", 
    "getDistRatio", 
    "isCameraDynamic", 
    "moveToPosition", 
    "reload", 
    "setMaxDist", 
    "teleport", 
    "update", 
    "writeUserPreferences"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.CameraWithSettings", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__applyNoiseImpulse

- Kind: method
- Signature: (self, noiseMagnitude)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "noiseMagnitude"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__calcAimOffset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__calcSmoothingPivotDelta

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deltaTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__cameraUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__enableSwitchers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updateTransitionEnabled"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getActiveDistRangeForArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getCameraAcceleration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getCameraScrollMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getDistRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getPivotPosition

- Kind: method
- Signature: (self, pivotHeight)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pivotHeight"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getTransitionCamDist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__readDynamicDistRangeData

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__updateCameraYaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__updateOscillator

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deltaTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera._getMouseSensitivitySettingKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera._handleSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera._makeCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera._readBaseCfg

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera._readUserCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera._updateSettingsFromServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera.aimingSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera.applyDistantImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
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
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera.applyImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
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
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera.calcVisibleAreaRatio

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onChangeControlMode"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "targetPos", 
      "saveDist", 
      "switchToPos", 
      "switchToPlace"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera.enableDynamicCamera

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera.getCamDistRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera.getCamTransitionDist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera.getCurSense

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera.getCurrentCamDist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera.getDistRatio

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera.isCameraDynamic

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera.moveToPosition

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera.setMaxDist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera.teleport

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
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
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.StrategicCamera.writeUserPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.VEHICLE_BUNKER_TURRET_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.avatar_input_handler.control_modes.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 148, 
  "attribute_names": [
    "_Vehicle__appearanceCache", 
    "_Vehicle__checkDelayedRespawn", 
    "_Vehicle__getCollisionComponent", 
    "_Vehicle__getDynamicImpulse", 
    "_Vehicle__getImpulse", 
    "_Vehicle__initAdditionalFilters", 
    "_Vehicle__logVehicle", 
    "_Vehicle__onActivateAppearance", 
    "_Vehicle__onAppearanceReady", 
    "_Vehicle__onCreateAppearanceComponents", 
    "_Vehicle__onVehicleDeath", 
    "_Vehicle__onVehicleInfoAdded", 
    "_Vehicle__resetAppearance", 
    "_Vehicle__setDamageStickers", 
    "_Vehicle__settingsCore", 
    "_Vehicle__showDynamicCollisionEffect", 
    "_Vehicle__showStaticCollisionEffect", 
    "_Vehicle__specialSounds", 
    "_Vehicle__startWGPhysics", 
    "_Vehicle__stopExtras", 
    "_Vehicle__stopWGPhysics", 
    "_Vehicle__updateCachedStunInfo", 
    "_Vehicle__updateModifiers", 
    "_isDestructibleMayBeBroken", 
    "activeGunIndexes", 
    "addCameraCollider", 
    "addModel", 
    "battleModifiers", 
    "calcMaxComponentIdx", 
    "cameraTargetMatrix", 
    "changeVehicleExtrasSetting", 
    "collideSegmentExt", 
    "confirmTurretDetachment", 
    "deferredRespawnVehicle", 
    "delModel", 
    "drawEdge", 
    "dualGunIndex", 
    "events", 
    "getAimParams", 
    "getBounds", 
    "getDescr", 
    "getExtraHitPoint", 
    "getGunBurstParams", 
    "getMasterVehID", 
    "getMatinfo", 
    "getOptionalDevices", 
    "getServerGunAngles", 
    "getSiegeSwitchTimeLeft", 
    "getSpeed", 
    "getStunInfo", 
    "getVehicleMechanicComponent", 
    "getVseContextInstance", 
    "guiSessionProvider", 
    "hasMovingFlags", 
    "hasSpeedometer", 
    "isAlive", 
    "isEnteringWorld", 
    "isMainMultiGun", 
    "isOnFire", 
    "isPitchHullAimingAvailable", 
    "isPlayerTeam", 
    "isPostmortemViewPointDefined", 
    "isScout", 
    "isTrackWithinTrack", 
    "isTurretDetached", 
    "isTurretDetachmentConfirmationNeeded", 
    "isTurretMarkedForDetachment", 
    "isWheeledTech", 
    "label", 
    "lobbyContext", 
    "maxHealth", 
    "notifyInputKeysDown", 
    "onActiveDualGunChanged", 
    "onArenaDestroyed", 
    "onDebuffEffectApplied", 
    "onDestroy", 
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed", 
    "onEnterWorld", 
    "onExtraHitted", 
    "onHealthChanged", 
    "onLeaveWorld", 
    "onPushed", 
    "onSiegeStateUpdated", 
    "onStaticCollision", 
    "onVehiclePickup", 
    "quickShellChangerIsActive", 
    "refreshNationalVoice", 
    "reload", 
    "removeCameraCollider", 
    "removeEdge", 
    "resetProperties", 
    "respawnVehicle", 
    "set_burnoutLevel", 
    "set_crewCompactDescrs", 
    "set_customRoleSlotTypeId", 
    "set_damageStickers", 
    "set_disabledSwitches", 
    "set_dotEffect", 
    "set_engineMode", 
    "set_enhancements", 
    "set_gunAnglesPacked", 
    "set_health", 
    "set_isBlockingCapture", 
    "set_isCrewActive", 
    "set_isHidden", 
    "set_isSpeedCapturing", 
    "set_isStrafing", 
    "set_onRespawnReloadTimeFactor", 
    "set_perks", 
    "set_perksRibbonNotify", 
    "set_postmortemViewPointName", 
    "set_publicInfo", 
    "set_publicStateModifiers", 
    "set_quickShellChangerFactor", 
    "set_remoteCamera", 
    "set_setups", 
    "set_setupsIndexes", 
    "set_siegeState", 
    "set_steeringAngles", 
    "set_stunInfo", 
    "set_vehPostProgression", 
    "set_wheelsScroll", 
    "set_wheelsState", 
    "show", 
    "showAmmoBayEffect", 
    "showCollisionEffect", 
    "showDamageFromExplosion", 
    "showDamageFromShot", 
    "showRammingEffect", 
    "showShooting", 
    "showSplashHitEffect", 
    "showVehicleCollisionEffect", 
    "speedInfo", 
    "startGUIVisual", 
    "startVisual", 
    "stopGUIVisual", 
    "stopVisual", 
    "turnoffThrottle", 
    "twinGunIndexes", 
    "typeCompDescr", 
    "updateLaserSight", 
    "updateStunInfo", 
    "updateTimeBetweenShots", 
    "wheelsScrollFilters", 
    "wheelsScrollSmoothed", 
    "wheelsSteeringFilters", 
    "wheelsSteeringSmoothed"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "cgf_script.entity_dyn_components.BWEntitiyComponentTracker", 
    "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
  ]
}

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__checkDelayedRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__getCollisionComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__getDynamicImpulse

- Kind: method
- Signature: (self, speed, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "speed", 
      "maxHealth"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__getImpulse

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "speed"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__initAdditionalFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__logVehicle

- Kind: method
- Signature: (self, logger, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "logger", 
      "msg"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1752, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__onActivateAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1947, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__onAppearanceReady

- Kind: method
- Signature: (self, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appearance"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__onCreateAppearanceComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__onVehicleDeath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDeadStarted"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__onVehicleInfoAdded

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__resetAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__setDamageStickers

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__showDynamicCollisionEffect

- Kind: method
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "energy", 
      "destrMaxHealth", 
      "hitPoint", 
      "surfNormal"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__showStaticCollisionEffect

- Kind: method
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "energy", 
      "effectIdx", 
      "hitPoint", 
      "normal", 
      "isTrackCollision", 
      "damageFactor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__startWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__stopExtras

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__stopWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__updateCachedStunInfo

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "endTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__updateModifiers

- Kind: method
- Signature: (self, addedExtras, removedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "addedExtras", 
      "removedExtras"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle._isDestructibleMayBeBroken

- Kind: method
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "chunkID", 
      "itemIndex", 
      "matKind", 
      "itemFilename", 
      "itemScale", 
      "vehSpeed"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.activeGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.addCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.addModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.calcMaxComponentIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.cameraTargetMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.changeVehicleExtrasSetting

- Kind: method
- Signature: (self, extraName, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "extraName", 
      "newValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.collideSegmentExt

- Kind: method
- Signature: (self, startPoint, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "startPoint", 
      "endPoint"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.confirmTurretDetachment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.deferredRespawnVehicle

- Kind: method
- Signature: (vehicleObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleObj"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.delModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1799, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.drawEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceSimpleEdge"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.dualGunIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.getAimParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.getBounds

- Kind: method
- Signature: (self, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.getDescr

- Kind: method
- Signature: (self, respawnCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnCompactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.getExtraHitPoint

- Kind: method
- Signature: (self, extraIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extraIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.getGunBurstParams

- Kind: method
- Signature: (self, gunDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1932, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.getMasterVehID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.getMatinfo

- Kind: method
- Signature: (self, partIndex, matKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "partIndex", 
      "matKind"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.getOptionalDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.getServerGunAngles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.getSiegeSwitchTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.getSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.getStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.getVehicleMechanicComponent

- Kind: method
- Signature: (self, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mechanicKey"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.getVseContextInstance

- Kind: method
- Signature: (self, contextName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contextName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1922, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.hasMovingFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.isEnteringWorld

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.isMainMultiGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.isOnFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1886, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.isPitchHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.isPlayerTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.isPostmortemViewPointDefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.isTurretDetachmentConfirmationNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.isTurretMarkedForDetachment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.notifyInputKeysDown

- Kind: method
- Signature: (self, movementDir, rotationDir, handbrakeFired)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "movementDir", 
      "rotationDir", 
      "handbrakeFired"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.onActiveDualGunChanged

- Kind: method
- Signature: (self, dualGunIndex, switchTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dualGunIndex", 
      "switchTimes"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.onArenaDestroyed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.onDebuffEffectApplied

- Kind: method
- Signature: (self, applied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "applied"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.onEnterWorld

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.onExtraHitted

- Kind: method
- Signature: (self, extraIndex, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "extraIndex", 
      "hitPoint"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.onHealthChanged

- Kind: method
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "newHealth", 
      "oldHealth", 
      "attackerID", 
      "attackReasonID", 
      "attackReasonExtID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.onPushed

- Kind: method
- Signature: (self, x, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "z"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.onSiegeStateUpdated

- Kind: method
- Signature: (self, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newState", 
      "timeToNextMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.onStaticCollision

- Kind: method
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "energy", 
      "point", 
      "normal", 
      "miscFlags", 
      "damage", 
      "destrEffectIdx", 
      "destrMaxHealth"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.onVehiclePickup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.quickShellChangerIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.refreshNationalVoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.removeCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.removeEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceSimpleEdge"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.resetProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.respawnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vID", 
      "compactDescr", 
      "outfitCompactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_burnoutLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_crewCompactDescrs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1088, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_customRoleSlotTypeId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_damageStickers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 969, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_disabledSwitches

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_dotEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_engineMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_enhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_gunAnglesPacked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1020, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_health

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_isBlockingCapture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_isCrewActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1041, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_isHidden

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_isSpeedCapturing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1052, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_isStrafing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_onRespawnReloadTimeFactor

- Kind: method
- Signature: (self, _None)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_None"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_perks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_perksRibbonNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_postmortemViewPointName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_publicInfo

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_publicStateModifiers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_quickShellChangerFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_remoteCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_setups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_setupsIndexes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_siegeState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_steeringAngles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_stunInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_vehPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_wheelsScroll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.set_wheelsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 952, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.show

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "show"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.showAmmoBayEffect

- Kind: method
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "mode", 
      "fireballVolume", 
      "projectedTurretSpeed"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.showCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "hitPos", 
      "collisionEffectName", 
      "collisionNormal", 
      "isTracks", 
      "damageFactor", 
      "impulse", 
      "pcEnergy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "collisionVehicle", 
      "", 
      "False", 
      "0", 
      "", 
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.showDamageFromExplosion

- Kind: method
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "attackerID", 
      "center", 
      "effectsIndex", 
      "damage", 
      "damageFactor", 
      "gunInstallationIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.showDamageFromShot

- Kind: method
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "attackerID", 
      "hitPoints", 
      "effectsIndex", 
      "prefabEffIndex", 
      "damage", 
      "damageFactor", 
      "lastMaterialIsShield", 
      "shellVelocity", 
      "gunInstallationIndex"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.showRammingEffect

- Kind: method
- Signature: (self, energy, speedDiff, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "energy", 
      "speedDiff", 
      "point"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.showShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "burstCount", 
      "currentGuns", 
      "shellType", 
      "isPredictedShot"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.showSplashHitEffect

- Kind: method
- Signature: (self, effectsIndex, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectsIndex", 
      "damageFactor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.showVehicleCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "pos", 
      "delta_spd", 
      "energy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.speedInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.startGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.startVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.stopGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.stopVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.turnoffThrottle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.twinGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.typeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.updateLaserSight

- Kind: method
- Signature: (self, vehicleID, isTakesAim, beamMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isTakesAim", 
      "beamMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.updateStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.updateTimeBetweenShots

- Kind: method
- Signature: (self, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1939, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.avatar_input_handler.control_modes.Vehicle.wheelsScrollFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.wheelsScrollSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.wheelsSteeringFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.Vehicle.wheelsSteeringSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

### story_mode.avatar_input_handler.control_modes.targetIsBunker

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
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 35, 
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

- story_mode.avatar_input_handler.control_modes.AracdeMinefieldControleMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.AracdeMinefieldControleMode._createCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.AracdeMinefieldControleMode — INHERITS → AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__applyNoiseImpulse (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calcAimMatrix (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calcAimOffset (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calcFocalPoint (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calcRelativeDist (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__changeZoomState (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__checkNewDistance (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__getVehicleMProv (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__hideCommanderCamHint (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__isSettingsEnabled (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__keepCameraOrientation (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__onRecreateDevice (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setCameraAimPoint (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setCameraPosition (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setVehicleMProv (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setupCameraProviders (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setupCameraTransition (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__startInputInertiaTransition (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__update (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__updateAdvancedCollision (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__updateAngles (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__updateCollideAnimator (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__updateOscillators (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._cameraUpdate (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._createCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._getConfigsKey (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._getFovRatio (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._handleSettingsChange (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._makeCfg (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._readBaseCfg (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._readConfigs (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._readUserCfg (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._setDynamicCollisions (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._updateCameraSettings (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._updateProperties (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera._updateSettingsFromServer (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.applyDistantImpulse (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.applyImpulse (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.cloneState (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.create (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.destroy (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.disable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.enable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.enableDynamicCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.focusOnPos (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.getCameraDistance (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.getPivotSettings (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.getTargetMProv (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.handleKeyEvent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.inputInertiaTeleport (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.isCameraDynamic (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.isInArcadeZoomState (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.reinitMatrix (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.reload (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.restartCameraTransition (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.setCameraDistance (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.setPivotSettings (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.setToVehicleDirection (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.setUserConfigValue (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.setYawPitch (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.shiftCamPos (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.update (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeCamera.writeUserPreferences (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.ArcadeCamera.aimingSystem (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.ArcadeCamera.angles (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.ArcadeCamera.camera (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.ArcadeCamera.isCamInTransition (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.ArcadeCamera.vehicleMProv (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — INHERITS → AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera — INHERITS → helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeControlMode._ArcadeControlMode__activateAlternateMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeControlMode._ArcadeControlMode__getSpgAlternativeMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeControlMode._setupCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeControlMode.create (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeControlMode.destroy (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeControlMode.enable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeControlMode.handleKeyEvent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeControlMode.handleMouseEvent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeControlMode.onChangeControlModeByScroll (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeControlMode.onMinimapClicked (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeControlMode.setForcedGuiControlMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.ArcadeControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.ArcadeControlMode.postmortemCamParams (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode — INHERITS → AvatarInputHandler.control_modes._GunControlMode (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.exit (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.getCtx (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.start (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.stop (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.battleCache (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.dynamic (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.invitations (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.shared (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.create (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.destroy (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.disable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.enable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.enableSwitchAutorotationMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.getAimingMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.getDesiredShotPoint (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.getPreferredAutorotationMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.handleKeyEvent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.handleMouseEvent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.isManualBind (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.isSelfVehicle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.onAutorotationChanged (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.onMinimapClicked (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.onRecreateDevice (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.onSwitchViewpoint (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.prerequisites (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.resetAimingMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.resetGunMarkers (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.selectPlayer (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.selectViewPoint (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.setAimingMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.setForcedGuiControlMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.setGUIVisible (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.setGunMarkerFlag (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.setObservedVehicle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.updateGunMarker (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.updateShootingStatus (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IControlMode.updateTrajectory (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.IStoryModeController.missions (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.IStoryModeController.settings (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IStoryModeController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.LockTargetDisabler — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.LockTargetDisabler._isLockTargetDisabled (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.LockTargetDisabler — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.LockTargetDisabler.handleKeyEvent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.LockTargetDisabler — INHERITS → AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.MapCaseControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.MapCaseControlMode._createCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.MapCaseControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.MapCaseControlMode._getCameraDesiredShotPoint (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.MapCaseControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.MapCaseControlMode._getPreferedPositionOnQuit (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.MapCaseControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.MapCaseControlMode._initCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.MapCaseControlMode — INHERITS → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode._isLockTargetDisabled (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode.handleKeyEvent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode.onChangeControlModeByScroll (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode.isWinMessageShown (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode — INHERITS → story_mode.avatar_input_handler.control_modes.LockTargetDisabler (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode — INHERITS → story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.OnboardingSniperControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.OnboardingSniperControlMode._isLockTargetDisabled (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.OnboardingSniperControlMode — INHERITS → AvatarInputHandler.control_modes.SniperControlMode (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.OnboardingSniperControlMode — INHERITS → story_mode.avatar_input_handler.control_modes.LockTargetDisabler (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SMEntityViewMode._showMessage (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SMEntityViewMode.create (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SMEntityViewMode.destroy (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SMEntityViewMode.disable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SMEntityViewMode.enable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SMEntityViewMode.handleKeyEvent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SMEntityViewMode.handleMouseEvent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SMEntityViewMode.isEnabled (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SMEntityViewMode.isSelfVehicle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.SMEntityViewMode.camera (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.SMEntityViewMode.curVehicleID (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode — INHERITS → AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.SMStrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SMStrategicCamera._getConfigsKey (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMStrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SMStrategicCamera._getPlayerPosition (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMStrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SMStrategicCamera._tick (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMStrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SMStrategicCamera.disable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMStrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SMStrategicCamera.enable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMStrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SMStrategicCamera.update (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMStrategicCamera — INHERITS → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.SMStrategicMapCaseControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SMStrategicMapCaseControlMode._createCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMStrategicMapCaseControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SMStrategicMapCaseControlMode.enable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMStrategicMapCaseControlMode — INHERITS → AvatarInputHandler.MapCaseMode.MapCaseControlMode (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.STAGES — INHERITS → constants.EQUIPMENT_STAGES (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.STAGES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.SniperControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SniperControlMode._SniperControlMode__isFullStabilizationRequired (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SniperControlMode._SniperControlMode__onDescriptorDevicesChanged (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SniperControlMode._SniperControlMode__setupBinoculars (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SniperControlMode._setupCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SniperControlMode.create (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SniperControlMode.destroy (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SniperControlMode.disable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SniperControlMode.enable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SniperControlMode.enableLensEffects (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SniperControlMode.enableSwitchAutorotationMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SniperControlMode.getPreferredAutorotationMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SniperControlMode.handleKeyEvent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SniperControlMode.handleMouseEvent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SniperControlMode.onAutorotationChanged (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SniperControlMode.onChangeControlModeByScroll (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SniperControlMode.onRecreateDevice (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SniperControlMode.onSiegeStateChanged (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SniperControlMode.recreateCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SniperControlMode.setForcedGuiControlMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.SniperControlMode.setObservedVehicle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode — INHERITS → AvatarInputHandler.control_modes._GunControlMode (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.StoryModeArcadeCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StoryModeArcadeCamera.create (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StoryModeArcadeCamera — INHERITS → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera._setupCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera — INHERITS → AvatarInputHandler.control_modes.ArcadeControlMode (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlMode._isLockTargetDisabled (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlMode — INHERITS → story_mode.avatar_input_handler.control_modes.LockTargetDisabler (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlMode — INHERITS → story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.StoryModeArcadeMinefieldControlMode — INHERITS → AvatarInputHandler.MapCaseMode.AracdeMinefieldControleMode (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.StoryModeSniperControlMode — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StoryModeSniperControlMode._isLockTargetDisabled (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StoryModeSniperControlMode — INHERITS → AvatarInputHandler.control_modes.SniperControlMode (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.StoryModeSniperControlMode — INHERITS → story_mode.avatar_input_handler.control_modes.LockTargetDisabler (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__applyNoiseImpulse (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__calcAimOffset (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__calcSmoothingPivotDelta (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__cameraUpdate (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__enableSwitchers (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getActiveDistRangeForArena (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getCameraAcceleration (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getCameraScrollMultiplier (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getDistRange (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getPivotPosition (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getTransitionCamDist (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__readDynamicDistRangeData (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__updateCameraYaw (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__updateOscillator (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera._getConfigsKey (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera._handleSettingsChange (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera._makeCfg (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera._readBaseCfg (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera._readConfigs (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera._readUserCfg (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera._updateSettingsFromServer (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera.applyDistantImpulse (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera.applyImpulse (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera.calcVisibleAreaRatio (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera.create (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera.destroy (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera.disable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera.enable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera.enableDynamicCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera.getCamDistRange (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera.getCamTransitionDist (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera.getCurSense (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera.getCurrentCamDist (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera.getDistRatio (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera.isCameraDynamic (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera.moveToPosition (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera.reload (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera.setMaxDist (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera.teleport (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera.update (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.StrategicCamera.writeUserPreferences (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.StrategicCamera.aimingSystem (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.StrategicCamera.camera (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — INHERITS → AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.StrategicCamera — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.addCameraCollider (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.addModel (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.collideSegmentExt (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.delModel (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.drawEdge (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.getAimParams (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.getBounds (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.getDescr (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.getExtraHitPoint (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.getGunBurstParams (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.getMasterVehID (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.getMatinfo (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.getOptionalDevices (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.getServerGunAngles (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.getSpeed (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.getStunInfo (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.getVseContextInstance (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.isAlive (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.isOnFire (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.onArenaDestroyed (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.onDestroy (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.onEnterWorld (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.onExtraHitted (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.onHealthChanged (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.onLeaveWorld (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.onPushed (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.onStaticCollision (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.onVehiclePickup (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.refreshNationalVoice (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.reload (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.removeCameraCollider (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.removeEdge (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.resetProperties (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.respawnVehicle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_burnoutLevel (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_damageStickers (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_disabledSwitches (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_dotEffect (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_engineMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_enhancements (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_health (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_isCrewActive (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_isHidden (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_isStrafing (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_perks (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_publicInfo (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_remoteCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_setups (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_setupsIndexes (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_siegeState (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_steeringAngles (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_stunInfo (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_vehPostProgression (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_wheelsScroll (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.set_wheelsState (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.show (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.showCollisionEffect (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.showDamageFromShot (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.showRammingEffect (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.showShooting (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.showSplashHitEffect (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.startGUIVisual (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.startVisual (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.stopGUIVisual (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.stopVisual (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.turnoffThrottle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.updateLaserSight (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.updateStunInfo (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_METHOD → story_mode.avatar_input_handler.control_modes.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.activeGunIndexes (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.battleModifiers (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.dualGunIndex (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.events (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.hasMovingFlags (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.hasSpeedometer (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.isEnteringWorld (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.isMainMultiGun (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.isPlayerTeam (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.isScout (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.isTurretDetached (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.isWheeledTech (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.label (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.maxHealth (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.speedInfo (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.twinGunIndexes (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.typeCompDescr (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — DECLARES_PROPERTY → story_mode.avatar_input_handler.control_modes.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle — INHERITS → BigWorld.Entity (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.Vehicle — INHERITS → cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.Vehicle — INHERITS → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes — IMPORTS → AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes — IMPORTS → BigWorld (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes — IMPORTS → CommandMapping (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes — IMPORTS → GUI (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes — IMPORTS → Keys (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes — IMPORTS → Math (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes — IMPORTS → SoundGroups (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes — IMPORTS → account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes — IMPORTS → helpers.dependency (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes — IMPORTS → items.vehicles (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes — IMPORTS → math (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes — IMPORTS → math_utils (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes — IMPORTS → story_mode.gui.app_loader.observers (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:54Z | runtime_introspection | Read-only REPL inventory: 468 symbols and 487 relationships.
