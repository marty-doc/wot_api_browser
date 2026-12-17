# AvatarInputHandler.steel_hunter_control_modes runtime API

- Module: AvatarInputHandler.steel_hunter_control_modes
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:20Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### AvatarInputHandler.steel_hunter_control_modes

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "PostMortemControlMode", 
    "SHPostMortemControlMode", 
    "absolute_import"
  ]
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "OBSERVE_VEH_DATA", 
    "_IS_POSTMORTEM_DELAY_ENABLED", 
    "_PostMortemControlMode__CAM_FLUENCY", 
    "_PostMortemControlMode__aimOffset", 
    "_PostMortemControlMode__canSwitchVehicle", 
    "_PostMortemControlMode__connectToArena", 
    "_PostMortemControlMode__disconnectFromArena", 
    "_PostMortemControlMode__doPreBind", 
    "_PostMortemControlMode__fakeSwitchToVehicle", 
    "_PostMortemControlMode__finishCameraTransition", 
    "_PostMortemControlMode__getCameraTransitionDuration", 
    "_PostMortemControlMode__getInitialVehicleID", 
    "_PostMortemControlMode__getValidVehicleID", 
    "_PostMortemControlMode__getVehicleMatrix", 
    "_PostMortemControlMode__handleVehicleChange", 
    "_PostMortemControlMode__hasCameraTransitionDuration", 
    "_PostMortemControlMode__isVehicleSwitchFailed", 
    "_PostMortemControlMode__onArenaVehicleKilled", 
    "_PostMortemControlMode__onPeriodChange", 
    "_PostMortemControlMode__onRespawnInfoUpdated", 
    "_PostMortemControlMode__onVehicleFeedbackReceived", 
    "_PostMortemControlMode__onVehicleLeaveWorld", 
    "_PostMortemControlMode__processRespawn", 
    "_PostMortemControlMode__resetSwitchType", 
    "_PostMortemControlMode__setCurrentVehicleID", 
    "_PostMortemControlMode__startPostmortemDelay", 
    "_PostMortemControlMode__switch", 
    "_PostMortemControlMode__switchToVehicle", 
    "_PostMortemControlMode__switchToViewpoint", 
    "_PostMortemControlMode__transitionToCurrentVehicle", 
    "_destroyPostmortemDelay", 
    "_isPostmortemDelayEnabled", 
    "_onMatrixBound", 
    "_onPostmortemDelayStart", 
    "_onPostmortemDelayStop", 
    "_switchToCtrlMode", 
    "aimingMode", 
    "altTargetMode", 
    "camera", 
    "create", 
    "curPostmortemDelay", 
    "curVehicleID", 
    "destroy", 
    "disable", 
    "enable", 
    "getIsPostmortemDelayEnabled", 
    "guiSessionProvider", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isEnabled", 
    "isSelfVehicle", 
    "onRecreateDevice", 
    "onSwitchViewpoint", 
    "prerequisites", 
    "selectPlayer", 
    "selectViewPoint", 
    "setGUIVisible", 
    "setIsPostmortemDelayEnabled"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__canSwitchVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkArcadeCamTransition"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__connectToArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__disconnectFromArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__doPreBind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__fakeSwitchToVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__finishCameraTransition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__getCameraTransitionDuration

- Kind: method
- Signature: (self, sourceVehicleID, targetVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sourceVehicleID", 
      "targetVehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__getInitialVehicleID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestedID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__getValidVehicleID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__getVehicleMatrix

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__handleVehicleChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__hasCameraTransitionDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__isVehicleSwitchFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__onArenaVehicleKilled

- Kind: method
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "targetID", 
      "attackerID", 
      "equipmentID", 
      "reason", 
      "numVehiclesAffected"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__onPeriodChange

- Kind: method
- Signature: (self, period, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2531, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__onRespawnInfoUpdated

- Kind: method
- Signature: (self, respawnInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "vehicleID", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__onVehicleLeaveWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__processRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__resetSwitchType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__setCurrentVehicleID

- Kind: method
- Signature: (self, newVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newVehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__startPostmortemDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__switch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isNext"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__switchToVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "unbind"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__switchToViewpoint

- Kind: method
- Signature: (self, toId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__transitionToCurrentVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._destroyPostmortemDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._isPostmortemDelayEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._onMatrixBound

- Kind: method
- Signature: (self, isStatic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isStatic"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._onPostmortemDelayStart

- Kind: method
- Signature: (self, killerVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "killerVehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._onPostmortemDelayStop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._switchToCtrlMode

- Kind: method
- Signature: (self, targetMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.aimingMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.altTargetMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.curPostmortemDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.curVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1827, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.getIsPostmortemDelayEnabled

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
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
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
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
    "first_line": 2073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.isSelfVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.onSwitchViewpoint

- Kind: method
- Signature: (self, vehicleID, cameraPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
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
    "first_line": 2101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.selectPlayer

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.selectViewPoint

- Kind: method
- Signature: (self, pointID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pointID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2097, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.setIsPostmortemDelayEnabled

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.steel_hunter_control_modes.SHPostMortemControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_isPostmortemDelayEnabled"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.PostMortemControlMode"
  ]
}

### AvatarInputHandler.steel_hunter_control_modes.SHPostMortemControlMode._isPostmortemDelayEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.SHPostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/steel_hunter_control_modes.py", 
    "first_line": 7, 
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

- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__canSwitchVehicle (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__connectToArena (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__disconnectFromArena (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__doPreBind (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__fakeSwitchToVehicle (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__finishCameraTransition (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__getCameraTransitionDuration (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__getInitialVehicleID (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__getValidVehicleID (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__getVehicleMatrix (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__handleVehicleChange (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__hasCameraTransitionDuration (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__isVehicleSwitchFailed (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__onArenaVehicleKilled (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__onPeriodChange (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__onRespawnInfoUpdated (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__onVehicleFeedbackReceived (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__onVehicleLeaveWorld (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__processRespawn (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__resetSwitchType (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__setCurrentVehicleID (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__startPostmortemDelay (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__switch (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__switchToVehicle (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__switchToViewpoint (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__transitionToCurrentVehicle (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._destroyPostmortemDelay (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._isPostmortemDelayEnabled (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._onMatrixBound (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._onPostmortemDelayStart (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._onPostmortemDelayStop (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._switchToCtrlMode (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.create (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.getIsPostmortemDelayEnabled (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.isSelfVehicle (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.onSwitchViewpoint (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.prerequisites (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.selectPlayer (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.selectViewPoint (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.setIsPostmortemDelayEnabled (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_PROPERTY → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.aimingMode (Runtime property descriptor)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_PROPERTY → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.altTargetMode (Runtime property descriptor)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_PROPERTY → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.camera (Runtime property descriptor)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_PROPERTY → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.curPostmortemDelay (Runtime property descriptor)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_PROPERTY → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.curVehicleID (Runtime property descriptor)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — DECLARES_PROPERTY → AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.isEnabled (Runtime property descriptor)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — INHERITS → AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.steel_hunter_control_modes.SHPostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.steel_hunter_control_modes.SHPostMortemControlMode._isPostmortemDelayEnabled (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.SHPostMortemControlMode — INHERITS → AvatarInputHandler.control_modes.PostMortemControlMode (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:20Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 57 relationships.
