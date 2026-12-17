# gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:09Z
- Symbols: 265
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "AvatarInputHandler", 
    "BATTLE_MARKER_STATES", 
    "BattleReplay", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "ChatCommunicationComponent", 
    "DefaultMarkerSubType", 
    "ENTITY_IN_FOCUS_TYPE", 
    "EntityInFocusData", 
    "GAME", 
    "IArenaVehiclesController", 
    "INVALID_MARKER_ID", 
    "INVALID_MARKER_SUBTYPE", 
    "MARKER_DEFAULT_HIT_STATES", 
    "MARKER_EMPTY_HIT_STATE", 
    "MARKER_FREQUENT_HIT_STATES", 
    "MARKER_HIT_EVENTS", 
    "MAX_DISTANCE_TEMP_STICKY", 
    "MarkerPlugin", 
    "MarkerState", 
    "MarkerTimer", 
    "MarkerType", 
    "Math", 
    "PLAYER_GUI_PROPS", 
    "PROTO_TYPE", 
    "R", 
    "RespawnableVehicleMarkerPlugin", 
    "TARGET_CHAT_CMD_FLAG", 
    "VEHICLE_VIEW_STATE", 
    "VehicleActions", 
    "VehicleMarkerPlugin", 
    "_DEFAULT_ACTIVE_COMMAND_TIME", 
    "_EVENT_ID", 
    "_HELP_ME_STATE", 
    "_INNER_VEHICLE_MARKER_BOUNDS", 
    "_STATUS_EFFECTS_PRIORITY", 
    "_VEHICLE_MARKER_BOUNDS", 
    "_VEHICLE_MARKER_BOUNDS_MIN_SCALE", 
    "_VEHICLE_MARKER_CULL_DISTANCE", 
    "_VEHICLE_MARKER_MIN_SCALE", 
    "absolute_import", 
    "almostEqual", 
    "avatar_getter", 
    "backport", 
    "constants", 
    "defaultdict", 
    "g_messengerEvents", 
    "g_playerEvents", 
    "isHunterBot", 
    "isSpawnedBot", 
    "markers", 
    "namedtuple", 
    "partial", 
    "proto_getter", 
    "settings", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
  "attribute_names": [
    "DEFAULT_AIH_WORLD_ID", 
    "_AvatarInputHandler__adjustImpulse", 
    "_AvatarInputHandler__aimOffset", 
    "_AvatarInputHandler__canReceiveServerGunMarker", 
    "_AvatarInputHandler__checkSections", 
    "_AvatarInputHandler__constructComponents", 
    "_AvatarInputHandler__ctrlModeName", 
    "_AvatarInputHandler__identifyVehicleType", 
    "_AvatarInputHandler__isModeSwitchInPrebattlePossible", 
    "_AvatarInputHandler__onArenaStarted", 
    "_AvatarInputHandler__onRecreateDevice", 
    "_AvatarInputHandler__onSettingsChanged", 
    "_AvatarInputHandler__onVehicleMatrixBindingChanged", 
    "_AvatarInputHandler__setInitialControlMode", 
    "_AvatarInputHandler__setupCtrls", 
    "_DYNAMIC_CAMERAS_ENABLED_KEY", 
    "_readCfg", 
    "activatePostmortem", 
    "appLoader", 
    "ctrl", 
    "ctrlModeName", 
    "ctrls", 
    "deactivatePostmortem", 
    "dualGunControl", 
    "enableDynamicCamera", 
    "enableHullLock", 
    "getAimingMode", 
    "getAutorotation", 
    "getDeathReason", 
    "getDesiredShotPoint", 
    "getKillerVehicleID", 
    "getMarkerPoint", 
    "getTargeting", 
    "handleAxisEvent", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isATSPG", 
    "isAllowToSwitchPositionOrFPV", 
    "isCameraDynamic", 
    "isControlModeChangeAllowed", 
    "isDetached", 
    "isDualGun", 
    "isFlashBangAllowed", 
    "isGuiVisible", 
    "isHullLockEnabled", 
    "isMagneticAimEnabled", 
    "isObserverFPV", 
    "isSPG", 
    "isSniperStabilized", 
    "isStarted", 
    "isToControlModeSwitchEnabled", 
    "isTwinGun", 
    "movingToRespawnBase", 
    "notifyCameraChanged", 
    "onControlModeChanged", 
    "onExplosionImpulse", 
    "onMinimapClicked", 
    "onObserverControlModeChanged", 
    "onProjectileHit", 
    "onSpecificImpulse", 
    "onVehicleCollision", 
    "onVehicleDeath", 
    "onVehicleShaken", 
    "prerequisites", 
    "reloadDynamicSettings", 
    "remoteCameraSender", 
    "selectPlayer", 
    "setAimingMode", 
    "setAutorotation", 
    "setForcedGuiControlMode", 
    "setGUIVisible", 
    "setKillerVehicleID", 
    "setObservedVehicle", 
    "settingsCore", 
    "showClientGunMarkers", 
    "showServerGunMarker", 
    "siegeModeControl", 
    "siegeModeNotifier", 
    "start", 
    "stop", 
    "switchAutorotation", 
    "updateClientGunMarker", 
    "updateDualAccGunMarker", 
    "updateServerGunMarker", 
    "updateShootingStatus"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer", 
    "components_base.component_controller.ComponentController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__adjustImpulse

- Kind: method
- Signature: (self, impulseDir, impulseValue, camera, impulsePosition, vehicleSensitivity, impulseReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "impulseDir", 
      "impulseValue", 
      "camera", 
      "impulsePosition", 
      "vehicleSensitivity", 
      "impulseReason"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__checkSections

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__constructComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__identifyVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible

- Kind: method
- Signature: (self, eMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__onArenaStarted

- Kind: method
- Signature: (self, period, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1456, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged

- Kind: method
- Signature: (self, isStatic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isStatic"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__setInitialControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__setupCtrls

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._readCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.activatePostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.ctrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.ctrlModeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.ctrls

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.deactivatePostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.enableDynamicCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "enable", 
      "useHorizontalStabilizer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.enableHullLock

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getAimingMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getAutorotation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getDeathReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 786, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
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
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 642, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getKillerVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getMarkerPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getTargeting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.handleAxisEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.handleMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isATSPG

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isAllowToSwitchPositionOrFPV

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isCameraDynamic

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isControlModeChangeAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isDualGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isFlashBangAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isGuiVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isHullLockEnabled

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isMagneticAimEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isObserverFPV

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isSPG

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isSniperStabilized

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isToControlModeSwitchEnabled

- Kind: method
- Signature: (cls, eMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isTwinGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.movingToRespawnBase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.notifyCameraChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onControlModeChanged

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/AimingSystems/__init__.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onExplosionImpulse

- Kind: method
- Signature: (self, position, impulseValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "position", 
      "impulseValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onMinimapClicked

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "worldPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onObserverControlModeChanged

- Kind: method
- Signature: (self, eMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onProjectileHit

- Kind: method
- Signature: (self, position, caliber, sensitivity, isOwnShot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "caliber", 
      "sensitivity", 
      "isOwnShot"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onSpecificImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "impulse", 
      "specificCtrl"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onVehicleCollision

- Kind: method
- Signature: (self, vehicle, impactVelocity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "impactVelocity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onVehicleDeath

- Kind: method
- Signature: (self, vehicle, exploded)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "exploded"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onVehicleShaken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehicle", 
      "shakeReason", 
      "impulsePosition", 
      "impulseDir", 
      "caliber", 
      "sensitivity"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "1.0"
    ], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.reloadDynamicSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.remoteCameraSender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.selectPlayer

- Kind: method
- Signature: (self, vehId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setAimingMode

- Kind: method
- Signature: (self, enable, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enable", 
      "mode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setAutorotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bValue", 
      "triggeredByKey"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setForcedGuiControlMode

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 1126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setKillerVehicleID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "killerVehicleID", 
      "deathReasonID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 777, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setObservedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.showClientGunMarkers

- Kind: method
- Signature: (self, isShown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isShown"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.showServerGunMarker

- Kind: method
- Signature: (self, isShown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isShown"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.switchAutorotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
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
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.updateClientGunMarker

- Kind: method
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gunMarkerInfo", 
      "supportMarkersInfo", 
      "relaxTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.updateDualAccGunMarker

- Kind: method
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gunMarkerInfo", 
      "supportMarkersInfo", 
      "relaxTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.updateServerGunMarker

- Kind: method
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gunMarkerInfo", 
      "supportMarkersInfo", 
      "relaxTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.updateShootingStatus

- Kind: method
- Signature: (self, canShoot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "canShoot"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/__init__.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.BATTLE_MARKER_STATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE_STATE", 
    "BERSERKER_STATE", 
    "COMP7_AGGRESSIVE_DETECTION_STATE", 
    "COMP7_ALLY_SUPPORT_STATE", 
    "COMP7_AOE_HEAL_STATE", 
    "COMP7_AOE_INSPIRE_STATE", 
    "COMP7_ARTYLLERY_SUPPORT_STATE", 
    "COMP7_BERSERK_STATE", 
    "COMP7_CONCENTRATION_STATE", 
    "COMP7_FAST_RECHARGE_STATE", 
    "COMP7_HUNTER_STATE", 
    "COMP7_ILLUMINATION_FLARE_MARKER", 
    "COMP7_JUGGERNAUT_STATE", 
    "COMP7_MARCH_STATE", 
    "COMP7_POINT_RECON_STATE", 
    "COMP7_RISKY_ATTACK_HEAL_STATE", 
    "COMP7_RISKY_ATTACK_STATE", 
    "COMP7_SNIPER_STATE", 
    "COMP7_SURE_SHOT_STATE", 
    "CONFIRMED_STATE", 
    "DEBUFF_STATE", 
    "ENGINEER_STATE", 
    "FIRE_CIRCLE_STATE", 
    "FL_REGENERATION_KIT_STATE", 
    "HEALING_STATE", 
    "INSPIRED_STATE", 
    "INSPIRING_STATE", 
    "REPAIRING_STATE", 
    "SHOT_PASSION_STATE", 
    "STEALTH_STATE", 
    "STUN_STATE", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "THUNDER_STRIKE_STATE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.CTRL_MODE_NAME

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_checkNextState", 
    "_getMarkerFromTargetID", 
    "_onReplyFeedbackReceived", 
    "_setActiveState", 
    "_setMarkerReplied", 
    "_setMarkerRepliesAndCheckState", 
    "_setMarkerReplyCount", 
    "sessionProvider", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._checkNextState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "marker", 
      "forceUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._getMarkerFromTargetID

- Kind: method
- Signature: (self, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._onReplyFeedbackReceived

- Kind: method
- Signature: (self, targetID, replierID, markerType, oldReplyCount, newReplyCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "targetID", 
      "replierID", 
      "markerType", 
      "oldReplyCount", 
      "newReplyCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._setActiveState

- Kind: method
- Signature: (self, marker, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "marker", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._setMarkerReplied

- Kind: method
- Signature: (self, marker, isReplied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "marker", 
      "isReplied"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._setMarkerRepliesAndCheckState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "marker", 
      "count", 
      "isTargetForPlayer", 
      "checkState"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._setMarkerReplyCount

- Kind: method
- Signature: (self, marker, replyCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "marker", 
      "replyCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.DefaultMarkerSubType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALLY_MARKER_SUBTYPE", 
    "ENEMY_MARKER_SUBTYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ENTITY_IN_FOCUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DESTRUCTIBLE_ENTITY", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

EntityInFocusData(isInFocus, entityTypeInFocus)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "entityTypeInFocus", 
    "isInFocus"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new EntityInFocusData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new EntityInFocusData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData.entityTypeInFocus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData.isInFocus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.GAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "addVehicleInfo", 
    "getCtrlScope", 
    "invalidateArenaInfo", 
    "invalidateFogOfWarEnabledFlag", 
    "invalidateFogOfWarHiddenVehiclesFlag", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "updatePriorityChatCommand", 
    "updateTriggeredChatCommands", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IContactsController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vo", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "flags", 
      "vInfoVO", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "flags", 
      "vInfoVO", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.updatePriorityChatCommand

- Kind: method
- Signature: (self, vehicleID, chatCommand, durationMS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "chatCommand", 
      "durationMS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.updateTriggeredChatCommands

- Kind: method
- Signature: (self, chatCommands, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chatCommands", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.INVALID_MARKER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.INVALID_MARKER_SUBTYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MAX_DISTANCE_TEMP_STICKY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_createMarkerWithMatrix", 
    "_createMarkerWithPosition", 
    "_destroyMarker", 
    "_invokeMarker", 
    "_setMarkerActive", 
    "_setMarkerBoundEnabled", 
    "_setMarkerLocationOffset", 
    "_setMarkerMatrix", 
    "_setMarkerObjectInFocus", 
    "_setMarkerPlanarCullEnabled", 
    "_setMarkerPosition", 
    "_setMarkerRenderInfo", 
    "_setMarkerSticky", 
    "getMarkerSubtype", 
    "getMarkerType", 
    "getTargetIDFromMarkerID", 
    "invokeMarker", 
    "sessionProvider", 
    "setVisibility", 
    "settingsCore"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._createMarkerWithMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "symbol", 
      "matrixProvider", 
      "active", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      "CommonMarkerType.NORMAL"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._createMarkerWithPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "symbol", 
      "position", 
      "active", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "CommonMarkerType.NORMAL"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._destroyMarker

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._invokeMarker

- Kind: method
- Signature: (self, markerID, function, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "function"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerActive

- Kind: method
- Signature: (self, markerID, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "active"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerBoundEnabled

- Kind: method
- Signature: (self, markerID, isBoundEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "isBoundEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerLocationOffset

- Kind: method
- Signature: (self, markerID, minYOffset, maxYOffset, distanceForMinYOffset, maxBoost, boostStart)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "markerID", 
      "minYOffset", 
      "maxYOffset", 
      "distanceForMinYOffset", 
      "maxBoost", 
      "boostStart"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerMatrix

- Kind: method
- Signature: (self, markerID, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "matrix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerObjectInFocus

- Kind: method
- Signature: (self, markerID, isBoundEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "isBoundEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerPlanarCullEnabled

- Kind: method
- Signature: (self, markerID, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerPosition

- Kind: method
- Signature: (self, markerID, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "position"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerRenderInfo

- Kind: method
- Signature: (self, markerID, minScale, offset, innerOffset, cullDistance, boundsMinScale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "markerID", 
      "minScale", 
      "offset", 
      "innerOffset", 
      "cullDistance", 
      "boundsMinScale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerSticky

- Kind: method
- Signature: (self, markerID, isSticky)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "isSticky"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin.getMarkerSubtype

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin.getMarkerType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin.getTargetIDFromMarkerID

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin.invokeMarker

- Kind: method
- Signature: (self, markerID, function, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "function"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin.setVisibility

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MarkerState(statusID, isSourceVehicle)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSourceVehicle", 
    "statusID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MarkerState object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MarkerState object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState.isSourceVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState.statusID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_MarkerTimer__animated", 
    "_MarkerTimer__isSourceVehicle", 
    "_MarkerTimer__showCountdown", 
    "_MarkerTimer__statusID", 
    "_MarkerTimer__vehicleID", 
    "_hideView", 
    "_setViewSnapshot", 
    "_showView", 
    "getStatusID", 
    "remove"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer._hideView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/timer.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer._setViewSnapshot

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/timer.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer._showView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isBubble"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/timer.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer.getStatusID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/timer.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer.remove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/timer.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BASE_MARKER_TYPE", 
    "HEADQUARTER_MARKER_TYPE", 
    "INVALID_MARKER_TYPE", 
    "LOCATION_MARKER_TYPE", 
    "NON_INTERACTIVE", 
    "TARGET_POINT_MARKER_TYPE", 
    "VEHICLE_MARKER_TYPE", 
    "ZONE_MARKER_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getEnumValueByName"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerType.getEnumValueByName

- Kind: method
- Signature: (markerTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "markerTypeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_commands_consts.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_restoreMarker", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin._restoreMarker

- Kind: method
- Signature: (self, marker, vProxy, vInfo, guiProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "marker", 
      "vProxy", 
      "vInfo", 
      "guiProps"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 1132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 1128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.TARGET_CHAT_CMD_FLAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_VehicleActions__ACTIONS", 
    "getBitMask", 
    "isHunting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleActions.getBitMask

- Kind: method
- Signature: (actions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleActions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 1163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleActions.isHunting

- Kind: method
- Signature: (actions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleActions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 1173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 103, 
  "attribute_names": [
    "_VehicleMarkerPlugin__addMarkerToPool", 
    "_VehicleMarkerPlugin__callbackIDs", 
    "_VehicleMarkerPlugin__canUpdateStatus", 
    "_VehicleMarkerPlugin__checkInspireMarker", 
    "_VehicleMarkerPlugin__followingIgnoredTank", 
    "_VehicleMarkerPlugin__getVehicleMarkerPositionByVehicleID", 
    "_VehicleMarkerPlugin__handleCallback", 
    "_VehicleMarkerPlugin__hide", 
    "_VehicleMarkerPlugin__invalidateCurrentVehicle", 
    "_VehicleMarkerPlugin__isFPVVehicle", 
    "_VehicleMarkerPlugin__isStatusActive", 
    "_VehicleMarkerPlugin__isVehicleFocusAllowed", 
    "_VehicleMarkerPlugin__makeMarkerSticky", 
    "_VehicleMarkerPlugin__markerHitStates", 
    "_VehicleMarkerPlugin__onCameraChanged", 
    "_VehicleMarkerPlugin__onEquipmentComponentUpdated", 
    "_VehicleMarkerPlugin__onPlayerSpeaking", 
    "_VehicleMarkerPlugin__onRemoveCommandReceived", 
    "_VehicleMarkerPlugin__onSettingsChanged", 
    "_VehicleMarkerPlugin__onTeamChanged", 
    "_VehicleMarkerPlugin__onVehicleInFocus", 
    "_VehicleMarkerPlugin__onVehicleMarkerAdded", 
    "_VehicleMarkerPlugin__onVehicleMarkerRemoved", 
    "_VehicleMarkerPlugin__onVehicleModelChanged", 
    "_VehicleMarkerPlugin__removeMarkerCallback", 
    "_VehicleMarkerPlugin__removeMarkerCallbacks", 
    "_VehicleMarkerPlugin__setEntityName", 
    "_VehicleMarkerPlugin__setInFocusForPlayer", 
    "_VehicleMarkerPlugin__setupDynamic", 
    "_VehicleMarkerPlugin__showActionMarker", 
    "_VehicleMarkerPlugin__showDamageIcon", 
    "_VehicleMarkerPlugin__statusCompareFunction", 
    "_VehicleMarkerPlugin__stopActionMarker", 
    "_VehicleMarkerPlugin__targetedMarkerFromCppID", 
    "_VehicleMarkerPlugin__targetedTankMarkerID", 
    "_VehicleMarkerPlugin__updateDebuffMarker", 
    "_VehicleMarkerPlugin__updateFLRegenerationKitMarker", 
    "_VehicleMarkerPlugin__updateHealingMarker", 
    "_VehicleMarkerPlugin__updatePassiveEngineeringMarker", 
    "_VehicleMarkerPlugin__updateStealthRadarMarker", 
    "_addMarkerTimer", 
    "_clazz", 
    "_destroyVehicleMarker", 
    "_getActiveCommandTime", 
    "_getCullDistanceForVehicle", 
    "_getGuiPropsName", 
    "_getHitState", 
    "_getHitStateVO", 
    "_getImprovedRammingAnimationDamage", 
    "_getMarker2dType", 
    "_getMarkerFromTargetID", 
    "_getMarkerStatusPriority", 
    "_getMarkerSymbol", 
    "_getVehicleClassTag", 
    "_getVehicleDamageType", 
    "_getVehicleLevel", 
    "_getVehicleName", 
    "_hideVehicleMarker", 
    "_isSquadIndicatorEnabled", 
    "_markerTimers", 
    "_markers", 
    "_markersStates", 
    "_needsMarker", 
    "_onChatCommandTargetUpdate", 
    "_onReplyFeedbackReceived", 
    "_onSightPointerSpotted", 
    "_onVehicleFeedbackReceived", 
    "_onVehicleStateUpdated", 
    "_playerVehicleID", 
    "_removeMarkerTimer", 
    "_restoreMarker", 
    "_setHealthMarker", 
    "_setMarkerInitialState", 
    "_setMarkerRenderInfoWithArguments", 
    "_setVehicleInfo", 
    "_setVehicleInfoMarker", 
    "_setupHealth", 
    "_updateHealthMarker", 
    "_updateInspireMarker", 
    "_updateMarkerState", 
    "_updateMarkerTimer", 
    "_updateRepairingMarker", 
    "_updateStatusEffectTimer", 
    "_updateStatusMarkerState", 
    "_updateStunMarker", 
    "_updateVehicleHealth", 
    "addVehicleInfo", 
    "bwProto", 
    "getMarkerSubtype", 
    "getMarkerType", 
    "getTargetIDFromMarkerID", 
    "getVehicleMarker", 
    "getVehicleMarkerID", 
    "hideMarkerTimer", 
    "invalidateArenaInfo", 
    "invalidatePlayerStatus", 
    "invalidateVehiclesInfo", 
    "showMarkerTimer", 
    "start", 
    "stop", 
    "updateMarkerTimer", 
    "updateTargetDesignatorSpottedMarkerTimer", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__addMarkerToPool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "vInfo", 
      "vProxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__canUpdateStatus

- Kind: method
- Signature: (self, handle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handle"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 616, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__checkInspireMarker

- Kind: method
- Signature: (self, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "marker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__getVehicleMarkerPositionByVehicleID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__handleCallback

- Kind: method
- Signature: (self, markerID, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__hide

- Kind: method
- Signature: (self, handle, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "handle", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__invalidateCurrentVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isFPVVehicle

- Kind: method
- Signature: (vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isStatusActive

- Kind: method
- Signature: (statusID, activeStatuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "statusID", 
      "activeStatuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isVehicleFocusAllowed

- Kind: method
- Signature: (self, focusedMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focusedMarker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__makeMarkerSticky

- Kind: method
- Signature: (self, targetID, setSticky, isOneShot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "targetID", 
      "setSticky", 
      "isOneShot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 958, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onEquipmentComponentUpdated

- Kind: method
- Signature: (self, _, vehicleID, equipmentInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "vehicleID", 
      "equipmentInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onPlayerSpeaking

- Kind: method
- Signature: (self, accountDBID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountDBID", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 1095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onRemoveCommandReceived

- Kind: method
- Signature: (self, vehicleID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 1045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onTeamChanged

- Kind: method
- Signature: (self, teamID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teamID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 1109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleInFocus

- Kind: method
- Signature: (self, vehicleID, entityInFocusData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "entityInFocusData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleMarkerAdded

- Kind: method
- Signature: (self, vProxy, vInfo, guiProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vProxy", 
      "vInfo", 
      "guiProps"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleMarkerRemoved

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleModelChanged

- Kind: method
- Signature: (self, markerID, matrixProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "matrixProvider"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__removeMarkerCallback

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 1061, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__removeMarkerCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 1066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setEntityName

- Kind: method
- Signature: (self, vInfo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vInfo", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 810, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setInFocusForPlayer

- Kind: method
- Signature: (self, oldTargetID, oldTargetType, newTargetID, newTargetType, isOneShot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "oldTargetID", 
      "oldTargetType", 
      "newTargetID", 
      "newTargetType", 
      "isOneShot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setupDynamic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "marker", 
      "accountDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__showActionMarker

- Kind: method
- Signature: (self, handle, newAction, vehicleID, numberOfReplies, isTargetForPlayer, isPermanent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "handle", 
      "newAction", 
      "vehicleID", 
      "numberOfReplies", 
      "isTargetForPlayer", 
      "isPermanent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__statusCompareFunction

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "y"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__stopActionMarker

- Kind: method
- Signature: (self, markerID, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateDebuffMarker

- Kind: method
- Signature: (self, vehicleID, handle, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "handle", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 1074, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateFLRegenerationKitMarker

- Kind: method
- Signature: (self, vehicleID, handle, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "handle", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateHealingMarker

- Kind: method
- Signature: (self, vehicleID, handle, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "handle", 
      "duration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updatePassiveEngineeringMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "handle", 
      "isAttacker", 
      "enabled", 
      "animated"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 1080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateStealthRadarMarker

- Kind: method
- Signature: (self, vehicleID, handle, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "handle", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._addMarkerTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "handle", 
      "duration", 
      "statusID", 
      "showCountdown", 
      "isSourceVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._destroyVehicleMarker

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getActiveCommandTime

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getCullDistanceForVehicle

- Kind: method
- Signature: (self, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getGuiPropsName

- Kind: method
- Signature: (self, vInfo, guiProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vInfo", 
      "guiProps"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getHitState

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getHitStateVO

- Kind: method
- Signature: (self, eventID, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventID", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getImprovedRammingAnimationDamage

- Kind: method
- Signature: (self, attackerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attackerInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getMarker2dType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getMarkerFromTargetID

- Kind: method
- Signature: (self, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getMarkerStatusPriority

- Kind: method
- Signature: (self, markerState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 1086, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getMarkerSymbol

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getVehicleClassTag

- Kind: method
- Signature: (self, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getVehicleDamageType

- Kind: method
- Signature: (self, attackerInfo, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "attackerInfo", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getVehicleLevel

- Kind: method
- Signature: (self, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getVehicleName

- Kind: method
- Signature: (self, nameParts, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "nameParts", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._hideVehicleMarker

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._needsMarker

- Kind: method
- Signature: (self, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._onChatCommandTargetUpdate

- Kind: method
- Signature: (self, _, chatCommandStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "chatCommandStates"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._onReplyFeedbackReceived

- Kind: method
- Signature: (self, targetID, replierID, markerType, oldReplyCount, newReplyCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "targetID", 
      "replierID", 
      "markerType", 
      "oldReplyCount", 
      "newReplyCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._onSightPointerSpotted

- Kind: method
- Signature: (self, vehicleID, handle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "handle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "vehicleID", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 924, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._removeMarkerTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "handle", 
      "statusID", 
      "newEndTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._restoreMarker

- Kind: method
- Signature: (self, marker, vProxy, vInfo, guiProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "marker", 
      "vProxy", 
      "vInfo", 
      "guiProps"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setHealthMarker

- Kind: method
- Signature: (self, vehicleID, handle, newHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "handle", 
      "newHealth"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setMarkerInitialState

- Kind: method
- Signature: (self, marker, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "marker", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setMarkerRenderInfoWithArguments

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "markerID", 
      "minScale", 
      "offset", 
      "innerOffset", 
      "cullDistance", 
      "boundsMinScale"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0", 
      "<default:Math.Vector4>", 
      "<default:Math.Vector4>", 
      "1000000", 
      "<default:Math.Vector2>"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setVehicleInfo

- Kind: method
- Signature: (self, marker, vInfo, guiProps, nameParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "marker", 
      "vInfo", 
      "guiProps", 
      "nameParts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setVehicleInfoMarker

- Kind: method
- Signature: (self, vehicleID, handle, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "handle"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setupHealth

- Kind: method
- Signature: (self, marker, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "marker", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateHealthMarker

- Kind: method
- Signature: (self, vehicleID, handle, newHealth, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "handle", 
      "newHealth"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateInspireMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "handle", 
      "isSourceVehicle", 
      "isInactivation", 
      "endTime", 
      "duration", 
      "primary", 
      "animated", 
      "equipmentID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateMarkerState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "handle", 
      "newState", 
      "immediate", 
      "text", 
      "iconAnimation", 
      "isFrequent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateMarkerTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "handle", 
      "duration", 
      "statusID", 
      "showCountdown", 
      "isSourceVehicle", 
      "newEndTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateRepairingMarker

- Kind: method
- Signature: (self, vehicleID, handle, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "handle", 
      "duration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateStatusEffectTimer

- Kind: method
- Signature: (self, handle, statusID, leftTime, animated)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "handle", 
      "statusID", 
      "leftTime", 
      "animated"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateStatusMarkerState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isShown", 
      "handle", 
      "statusID", 
      "duration", 
      "animated", 
      "isSourceVehicle", 
      "blinkAnim"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateStunMarker

- Kind: method
- Signature: (self, vehicleID, handle, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "handle", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateVehicleHealth

- Kind: method
- Signature: (self, vehicleID, handle, newHealth, aInfo, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "handle", 
      "newHealth", 
      "aInfo", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vo", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.getMarkerSubtype

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.getMarkerType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.getTargetIDFromMarkerID

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.getVehicleMarker

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.getVehicleMarkerID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.hideMarkerTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "handle", 
      "statusID", 
      "currentlyActiveStatusID", 
      "animated", 
      "isSourceVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "flags", 
      "vInfoVO", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.showMarkerTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "handle", 
      "statusID", 
      "leftTime", 
      "animated", 
      "isSourceVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.updateMarkerTimer

- Kind: method
- Signature: (self, handle, leftTime, animated, statusID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "handle", 
      "leftTime", 
      "animated", 
      "statusID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.updateTargetDesignatorSpottedMarkerTimer

- Kind: method
- Signature: (self, vehicleID, handle, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "handle", 
      "ctrl"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins._DEFAULT_ACTIVE_COMMAND_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins._EVENT_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 84, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins._HELP_ME_STATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins._VEHICLE_MARKER_CULL_DISTANCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins._VEHICLE_MARKER_MIN_SCALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.almostEqual

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "a", 
      "b", 
      "epsilon"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0.0004"
    ], 
    "filename": "scripts/client/math_utils.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.isHunterBot

- Kind: function
- Signature: (vehicleTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleTags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/battle_royale.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.isSpawnedBot

- Kind: function
- Signature: (vehicleTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleTags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/battle_royale.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.namedtuple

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.partial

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.proto_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.proto_getter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__adjustImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__checkSections (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__constructComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__identifyVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__onArenaStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__onRecreateDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__setInitialControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__setupCtrls (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._readCfg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.activatePostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.deactivatePostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.enableDynamicCamera (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.enableHullLock (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getAimingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getDeathReason (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getDesiredShotPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getKillerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getMarkerPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getTargeting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.handleAxisEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.handleKeyEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.handleMouseEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isAllowToSwitchPositionOrFPV (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isCameraDynamic (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isControlModeChangeAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isHullLockEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isSniperStabilized (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isToControlModeSwitchEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.notifyCameraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onControlModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onExplosionImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onObserverControlModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onProjectileHit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onSpecificImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onVehicleCollision (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onVehicleDeath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onVehicleShaken (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.prerequisites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.reloadDynamicSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.selectPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setAimingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setForcedGuiControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setGUIVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setKillerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setObservedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.showClientGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.showServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.switchAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.updateClientGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.updateDualAccGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.updateServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.updateShootingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.ctrl (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.ctrlModeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.ctrls (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isATSPG (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isDetached (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isDualGun (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isFlashBangAllowed (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isGuiVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isMagneticAimEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isObserverFPV (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isSPG (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isTwinGun (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.remoteCameraSender (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — INHERITS → components_base.component_controller.ComponentController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.BATTLE_MARKER_STATES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._checkNextState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._getMarkerFromTargetID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._onReplyFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._setMarkerReplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._setMarkerRepliesAndCheckState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._setMarkerReplyCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent — INHERITS → gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.DefaultMarkerSubType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ENTITY_IN_FOCUS_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData.entityTypeInFocus (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData.isInFocus (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.GAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._createMarkerWithMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._createMarkerWithPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._destroyMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._invokeMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerBoundEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerLocationOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerObjectInFocus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerPlanarCullEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerRenderInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin.getMarkerSubtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin.getMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin.getTargetIDFromMarkerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin.invokeMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin.setVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin — INHERITS → gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState.isSourceVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState.statusID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer._hideView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer._showView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer.getStatusID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerType — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerType.getEnumValueByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin._restoreMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleActions — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleActions.getBitMask (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleActions — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleActions.isHunting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleActions — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__addMarkerToPool (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__canUpdateStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__checkInspireMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__getVehicleMarkerPositionByVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__handleCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__invalidateCurrentVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isFPVVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isStatusActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isVehicleFocusAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__makeMarkerSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onCameraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onEquipmentComponentUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onPlayerSpeaking (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onRemoveCommandReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onTeamChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleInFocus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleMarkerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleMarkerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleModelChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__removeMarkerCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__removeMarkerCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setEntityName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setInFocusForPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setupDynamic (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__showActionMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__statusCompareFunction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__stopActionMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateDebuffMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateFLRegenerationKitMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateHealingMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updatePassiveEngineeringMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateStealthRadarMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._addMarkerTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._destroyVehicleMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getActiveCommandTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getCullDistanceForVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getGuiPropsName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getHitState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getHitStateVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getImprovedRammingAnimationDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getMarker2dType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getMarkerFromTargetID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getMarkerStatusPriority (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getMarkerSymbol (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getVehicleClassTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getVehicleDamageType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getVehicleName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._hideVehicleMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._needsMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._onChatCommandTargetUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._onReplyFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._onSightPointerSpotted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._onVehicleFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._removeMarkerTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._restoreMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setHealthMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setMarkerInitialState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setMarkerRenderInfoWithArguments (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setVehicleInfoMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setupHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateHealthMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateInspireMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateMarkerState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateMarkerTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateRepairingMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateStatusEffectTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateStatusMarkerState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateStunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.getMarkerSubtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.getMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.getTargetIDFromMarkerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.getVehicleMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.getVehicleMarkerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.hideMarkerTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.showMarkerTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.updateMarkerTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.updateTargetDesignatorSpottedMarkerTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins._EVENT_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.proto_getter — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.proto_getter.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins — IMPORTS → Math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins — IMPORTS → constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins — IMPORTS → gui.Scaleform.daapi.view.battle.shared.markers2d.markers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins — IMPORTS → gui.Scaleform.daapi.view.battle.shared.markers2d.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:09Z | runtime_introspection | Read-only REPL inventory: 265 symbols and 263 relationships.
