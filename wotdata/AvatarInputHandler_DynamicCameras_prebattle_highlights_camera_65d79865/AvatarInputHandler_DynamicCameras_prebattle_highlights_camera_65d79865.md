# AvatarInputHandler.DynamicCameras.prebattle_highlights_camera runtime API

- Module: AvatarInputHandler.DynamicCameras.prebattle_highlights_camera
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:07Z
- Symbols: 81
- Resources: 0

## Runtime symbols

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ActiveCameraComponent", 
    "BigWorld", 
    "CGF", 
    "CameraComponent", 
    "DofComponent", 
    "FovComponent", 
    "FovExtended", 
    "IBattleSessionProvider", 
    "INITIAL_CAMERA_INDEX", 
    "PBH_CAMERA_EVENTS", 
    "PREBATTLE_SEQUENCE_EVENT_NAMES", 
    "PrebattleHighlightsCamera", 
    "TANK_CAMERA_TEMPLATE", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getGlobalTagStorage", 
    "getSpaceID", 
    "logging", 
    "math", 
    "partial", 
    "sequenceSubscribe"
  ]
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.ActiveCameraComponent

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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent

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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent.fluency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent"
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent"
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent.rotationSensitivity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent"
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent.zoomSensitivity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent"
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent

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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent.farDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent"
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent.farStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent"
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent.nearDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent"
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent.nearStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent"
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovComponent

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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovComponent.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovComponent"
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended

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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended._FovExtended__getActualDefaultVerticalFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended._FovExtended__setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended._FovExtended__setHorizontalFov

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.actualDefaultVerticalFov

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.calculateVerticalFov

- Kind: method
- Signature: (horizontalFovValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.clampFov

- Kind: method
- Signature: (fov)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.getFovAbsoluteValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.horizontalFov

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.instance

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.refreshFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.resetFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.setFovByAbsoluteValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.setFovByMultiplier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider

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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider", 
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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.INITIAL_CAMERA_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PREBATTLE_SEQUENCE_EVENT_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ON_ANIMATION", 
    "ON_FOCUS_CAMERA_0", 
    "ON_FOCUS_CAMERA_1", 
    "ON_FOCUS_CAMERA_2", 
    "ON_PBH_ENDS", 
    "ON_PET_HIGHLIGHT_ANIM", 
    "ON_START_PBH_STAGE"
  ], 
  "bases": []
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_PrebattleHighlightsCamera__applyCameraSettings", 
    "_PrebattleHighlightsCamera__getPBHCameraGo", 
    "_PrebattleHighlightsCamera__sessionProvider", 
    "_PrebattleHighlightsCamera__subscribeOnSeqEvents", 
    "_PrebattleHighlightsCamera__tryToChangeCamera", 
    "aimingSystem", 
    "disable", 
    "enable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera._PrebattleHighlightsCamera__applyCameraSettings

- Kind: method
- Signature: (self, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/prebattle_highlights_camera.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera._PrebattleHighlightsCamera__getPBHCameraGo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "size", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/prebattle_highlights_camera.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera._PrebattleHighlightsCamera__subscribeOnSeqEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/prebattle_highlights_camera.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera._PrebattleHighlightsCamera__tryToChangeCamera

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/prebattle_highlights_camera.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera.aimingSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera"
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/prebattle_highlights_camera.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/prebattle_highlights_camera.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.TANK_CAMERA_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera._logger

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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.getGlobalTagStorage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getGlobalTagStorage(spaceID: int) -> GenericComponents.GlobalTagStorage


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getGlobalTagStorage(spaceID: int) -> GenericComponents.GlobalTagStorage\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.getSpaceID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/avatar_getter.py", 
    "first_line": 598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.partial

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

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.sequenceSubscribe

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

sequenceSubscribe(arg0: int, arg1: unicode, arg2: Callable[[], None]) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "sequenceSubscribe(arg0: int, arg1: unicode, arg2: Callable[[], None]) -> None\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.ActiveCameraComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent.fluency (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent.name (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent.rotationSensitivity (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent.zoomSensitivity (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent.farDist (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent.farStart (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent.nearDist (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent.nearStart (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovComponent — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovComponent.value (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended._FovExtended__getActualDefaultVerticalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended._FovExtended__setEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended._FovExtended__setHorizontalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.calculateVerticalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.clampFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.getFovAbsoluteValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.instance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.refreshFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.resetFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.setFovByAbsoluteValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.setFovByMultiplier (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.actualDefaultVerticalFov (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.enabled (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.horizontalFov (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera._PrebattleHighlightsCamera__applyCameraSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera._PrebattleHighlightsCamera__getPBHCameraGo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera._PrebattleHighlightsCamera__subscribeOnSeqEvents (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera._PrebattleHighlightsCamera__tryToChangeCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera — IMPORTS → CGF (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera — IMPORTS → helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera — IMPORTS → logging (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:07Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 79 relationships.
