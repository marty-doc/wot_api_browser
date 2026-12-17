# AvatarInputHandler.DynamicCameras.twin_gun_camera runtime API

- Module: AvatarInputHandler.DynamicCameras.twin_gun_camera
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:09Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### AvatarInputHandler.DynamicCameras.twin_gun_camera

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BigWorld", 
    "SniperCamera", 
    "TwinGunAimingSystem", 
    "TwinGunAimingSystemRemote", 
    "TwinGunCamera", 
    "absolute_import", 
    "getCameraAsSettingsHolder"
  ]
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "_DEFAULT_CLIP_PLANE_SCALE", 
    "_DEFAULT_FOV", 
    "_DEFAULT_MAX_ACCELERATION_DURATION", 
    "_DYNAMIC_ENABLED", 
    "_FILTER_LENGTH", 
    "_MIN_REL_SPEED_ACC_SMOOTHING", 
    "_SNIPER_ZOOM_LEVEL", 
    "_SniperCamera__aimOffset", 
    "_SniperCamera__applyNoiseImpulse", 
    "_SniperCamera__applySerializedZoom", 
    "_SniperCamera__applyZoom", 
    "_SniperCamera__calcAimOffset", 
    "_SniperCamera__calcCurOscillatorAcceleration", 
    "_SniperCamera__cameraUpdate", 
    "_SniperCamera__getZooms", 
    "_SniperCamera__isPositionUnderwater", 
    "_SniperCamera__rotateAndZoom", 
    "_SniperCamera__setupCamera", 
    "_SniperCamera__setupZoom", 
    "_SniperCamera__showVehicle", 
    "_SniperCamera__updateCrosshairMatrix", 
    "_SniperCamera__updateOscillators", 
    "_SniperCamera__updateZoom", 
    "_SniperCamera__waitVehicle", 
    "_SniperCamera__zoomFactor", 
    "_aimingSystemClass", 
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
    "camera", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableDynamicCamera", 
    "isCameraDynamic", 
    "onRecreateDevice", 
    "reload", 
    "setMaxZoom", 
    "setSniperZoomSettings", 
    "update", 
    "writeUserPreferences"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.CameraWithSettings", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__applyNoiseImpulse

- Kind: method
- Signature: (self, noiseMagnitude)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "noiseMagnitude"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__applySerializedZoom

- Kind: method
- Signature: (self, zoomFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoomFactor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__applyZoom

- Kind: method
- Signature: (self, zoomFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoomFactor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__calcAimOffset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aimLocalTransform"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__calcCurOscillatorAcceleration

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deltaTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__cameraUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "allowModeChange"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__getZooms

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__isPositionUnderwater

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__rotateAndZoom

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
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
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__setupCamera

- Kind: method
- Signature: (self, targetPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__setupZoom

- Kind: method
- Signature: (self, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dz"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__showVehicle

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "show"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__updateCrosshairMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__updateOscillators

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deltaTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__updateZoom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__waitVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._aimingSystemClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._getMouseSensitivitySettingKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._handleSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._makeCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._readBaseCfg

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._readUserCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._updateSettingsFromServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.aimingSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.applyDistantImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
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
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.applyImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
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
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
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
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.enable

- Kind: method
- Signature: (self, targetPos, saveZoom)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetPos", 
      "saveZoom"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.enableDynamicCamera

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.isCameraDynamic

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.setMaxZoom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.setSniperZoomSettings

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz", 
      "updatedByKeyboard"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.writeUserPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "destroy", 
    "disable", 
    "enable", 
    "enableAutoRotation", 
    "enableHorizontalStabilizerRuntime", 
    "focusOnPos", 
    "forceFullStabilization", 
    "getDesiredShotPoint", 
    "getShotPoint", 
    "getZoom", 
    "gunPitch", 
    "handleMovement", 
    "onActiveGunChanged", 
    "onSiegeStateChanged", 
    "overrideZoom", 
    "resetIdealDirection", 
    "setTransitionTime", 
    "turretYaw", 
    "update"
  ], 
  "bases": [
    "BigWorld.DualGunAimingSystem"
  ]
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

destroy(self: BigWorld.TwinGunAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "destroy(self: BigWorld.TwinGunAimingSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

disable(self: BigWorld.TwinGunAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "disable(self: BigWorld.TwinGunAimingSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enable(self: BigWorld.TwinGunAimingSystem, target: Vector3, cb: BW::ScriptObject = None) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enable(self: BigWorld.TwinGunAimingSystem, target: Vector3, cb: BW::ScriptObject = None) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.enableAutoRotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enableAutoRotation(self: BigWorld.TwinGunAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enableAutoRotation(self: BigWorld.TwinGunAimingSystem, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.enableHorizontalStabilizerRuntime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enableHorizontalStabilizerRuntime(self: BigWorld.TwinGunAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enableHorizontalStabilizerRuntime(self: BigWorld.TwinGunAimingSystem, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.focusOnPos

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

focusOnPos(self: BigWorld.TwinGunAimingSystem, arg0: Vector3) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "focusOnPos(self: BigWorld.TwinGunAimingSystem, arg0: Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.forceFullStabilization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

forceFullStabilization(self: BigWorld.TwinGunAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "forceFullStabilization(self: BigWorld.TwinGunAimingSystem, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDesiredShotPoint(self: BigWorld.TwinGunAimingSystem) -> Optional[Vector3]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getDesiredShotPoint(self: BigWorld.TwinGunAimingSystem) -> Optional[Vector3]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.getShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getShotPoint(self: BigWorld.TwinGunAimingSystem) -> Optional[Vector3]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getShotPoint(self: BigWorld.TwinGunAimingSystem) -> Optional[Vector3]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.getZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getZoom(self: BigWorld.TwinGunAimingSystem) -> Optional[float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getZoom(self: BigWorld.TwinGunAimingSystem) -> Optional[float]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.gunPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.handleMovement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleMovement(self: BigWorld.TwinGunAimingSystem, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "handleMovement(self: BigWorld.TwinGunAimingSystem, arg0: float, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.onActiveGunChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onActiveGunChanged(self: BigWorld.TwinGunAimingSystem, arg0: List[int], arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "onActiveGunChanged(self: BigWorld.TwinGunAimingSystem, arg0: List[int], arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.onSiegeStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onSiegeStateChanged(self: BigWorld.TwinGunAimingSystem, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "onSiegeStateChanged(self: BigWorld.TwinGunAimingSystem, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.overrideZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

overrideZoom(self: BigWorld.TwinGunAimingSystem, arg0: float) -> Optional[float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "overrideZoom(self: BigWorld.TwinGunAimingSystem, arg0: float) -> Optional[float]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.resetIdealDirection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

resetIdealDirection(self: BigWorld.TwinGunAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "resetIdealDirection(self: BigWorld.TwinGunAimingSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.setTransitionTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTransitionTime(arg0: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setTransitionTime(arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.turretYaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: BigWorld.TwinGunAimingSystem, arg0: float) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "update(self: BigWorld.TwinGunAimingSystem, arg0: float) -> float\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "disable", 
    "enable", 
    "handleMovement", 
    "overrideZoom", 
    "update"
  ], 
  "bases": [
    "BigWorld.TwinGunAimingSystem"
  ]
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote.disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

disable(self: BigWorld.TwinGunAimingSystemRemote) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "disable(self: BigWorld.TwinGunAimingSystemRemote) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enable(self: BigWorld.TwinGunAimingSystemRemote, arg0: Vector3, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enable(self: BigWorld.TwinGunAimingSystemRemote, arg0: Vector3, arg1: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote.handleMovement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleMovement(self: BigWorld.TwinGunAimingSystemRemote, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "handleMovement(self: BigWorld.TwinGunAimingSystemRemote, arg0: float, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote.overrideZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

overrideZoom(self: BigWorld.TwinGunAimingSystemRemote, arg0: float) -> Optional[float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "overrideZoom(self: BigWorld.TwinGunAimingSystemRemote, arg0: float) -> Optional[float]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: BigWorld.TwinGunAimingSystemRemote, arg0: float) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "update(self: BigWorld.TwinGunAimingSystemRemote, arg0: float) -> float\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_aimingSystemClass", 
    "_readConfigs"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
  ]
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunCamera._aimingSystemClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/twin_gun_camera.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunCamera._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSec"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/twin_gun_camera.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.getCameraAsSettingsHolder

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/twin_gun_camera.py", 
    "first_line": 9, 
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

- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__applyNoiseImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__applySerializedZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__applyZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__calcAimOffset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__calcCurOscillatorAcceleration (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__getZooms (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__isPositionUnderwater (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__rotateAndZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__setupCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__setupZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__showVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__updateCrosshairMatrix (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__updateOscillators (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__updateZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__waitVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._aimingSystemClass (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.enableDynamicCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.isCameraDynamic (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.reload (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.setMaxZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.setSniperZoomSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.camera (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — INHERITS → AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote.handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote.overrideZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote — INHERITS → BigWorld.TwinGunAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.enableAutoRotation (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.enableHorizontalStabilizerRuntime (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.forceFullStabilization (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.getShotPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.getZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.onActiveGunChanged (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.overrideZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.resetIdealDirection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.setTransitionTime (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.gunPitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.turretYaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — INHERITS → BigWorld.DualGunAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunCamera._aimingSystemClass (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunCamera — INHERITS → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.twin_gun_camera — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:09Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 73 relationships.
