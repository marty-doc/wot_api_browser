# gui.Scaleform.daapi.view.battle.shared.markers2d.plugins runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.markers2d.plugins
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:07Z
- Symbols: 441
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 88, 
  "attribute_names": [
    "AUTOCOMMIT_COMMAND_NAMES", 
    "AreaMarker", 
    "AreaMarkerPlugin", 
    "AreaStaticMarkerPlugin", 
    "AvatarInputHandler", 
    "BINDING_ID", 
    "BaseAreaMarkerPlugin", 
    "BaseMarker", 
    "BattleReplay", 
    "BigWorld", 
    "COMMAND_NAME_TO_LOCATION_MARKER_SUBTYPE", 
    "CTRL_MODE_NAME", 
    "CallbackDataNames", 
    "ChatCommunicationComponent", 
    "CommonMarkerType", 
    "ControlModePlugin", 
    "DeathCamEvent", 
    "DefaultMarkerSubType", 
    "EquipmentsMarkerPlugin", 
    "EventBusPlugin", 
    "GRAPHICS", 
    "GameEvent", 
    "GuiColorsLoader", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "IMarkersManager", 
    "INGAME_GUI", 
    "INVALID_COMMAND_ID", 
    "INVALID_MARKER_ID", 
    "INVALID_MARKER_SUBTYPE", 
    "INVALID_TARGET_ID", 
    "IPlugin", 
    "ISettingsCore", 
    "LocationMarker", 
    "LocationMarkerSubType", 
    "MARKERS", 
    "MAX_DISTANCE_TEMP_STICKY", 
    "Marker", 
    "MarkerPlugin", 
    "MarkerType", 
    "Math", 
    "Matrix", 
    "RANDOM_BATTLE_BASE_ID", 
    "ReplyStateForMarker", 
    "SettingsPlugin", 
    "TeamsOrControlsPointsPlugin", 
    "VEHICLE_VIEW_STATE", 
    "VehicleMarkerSetting", 
    "VehicleMarkerTargetPlugin", 
    "VehicleMarkerTargetPluginReplayPlaying", 
    "VehicleMarkerTargetPluginReplayRecording", 
    "_ACTIONS", 
    "_AREA_STATIC_MARKER_DEFAULT_CREATED_TIME", 
    "_BASE_MARKER_BOUNDS", 
    "_BASE_MARKER_BOUND_MIN_SCALE", 
    "_BASE_MARKER_MIN_SCALE", 
    "_EQUIPMENT_DEFAULT_INTERVAL", 
    "_EQUIPMENT_DELAY_FORMAT", 
    "_EVENT_ID", 
    "_INNER_BASE_MARKER_BOUNDS", 
    "_INNER_STATIC_MARKER_BOUNDS", 
    "_LOCATION_SUBTYPE_TO_FLASH_SYMBOL_NAME", 
    "_STATIC_MARKER_BOUNDS", 
    "_STATIC_MARKER_BOUNDS_MIN_SCALE", 
    "_STATIC_MARKER_CULL_DISTANCE", 
    "_STATIC_MARKER_MIN_SCALE", 
    "_logger", 
    "absolute_import", 
    "aih_global_binding", 
    "avatar_getter", 
    "constants", 
    "defaultdict", 
    "dependency", 
    "findFirst", 
    "g_eventBus", 
    "g_locationPointManager", 
    "g_playerEvents", 
    "getUniqueTeamOrControlPointID", 
    "i18n", 
    "logging", 
    "makeCallbackWeak", 
    "markers", 
    "nextTick", 
    "partial", 
    "round_py2_style", 
    "settings", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getBCMarkerType", 
    "getTargetID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarker.getBCMarkerType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarker.getTargetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_AreaStaticMarkerPlugin__checkMarkers", 
    "_AreaStaticMarkerPlugin__clazz", 
    "_AreaStaticMarkerPlugin__defaultPostfix", 
    "_AreaStaticMarkerPlugin__makeMarkerSticky", 
    "_AreaStaticMarkerPlugin__onArenaPeriodBattleState", 
    "_AreaStaticMarkerPlugin__onArenaPeriodChange", 
    "_AreaStaticMarkerPlugin__onStaticMarkerAdded", 
    "_AreaStaticMarkerPlugin__onStaticMarkerRemoved", 
    "_AreaStaticMarkerPlugin__onVehicleStateUpdated", 
    "_AreaStaticMarkerPlugin__prevPeriod", 
    "_AreaStaticMarkerPlugin__setInFocusForPlayer", 
    "_BOOST_START", 
    "_DISTANCE_FOR_MIN_Y_OFFSET", 
    "_MAX_Y_BOOST", 
    "_MAX_Y_OFFSET", 
    "_MIN_Y_OFFSET", 
    "_getMarkerFromTargetID", 
    "_markers", 
    "getMarkerSubtype", 
    "getMarkerType", 
    "getTargetIDFromMarkerID", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__checkMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__makeMarkerSticky

- Kind: method
- Signature: (self, targetID, setSticky)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "setSticky"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__onArenaPeriodBattleState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1072, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__onArenaPeriodChange

- Kind: method
- Signature: (self, period, endTime, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "period", 
      "endTime"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__onStaticMarkerAdded

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "areaID", 
      "creatorID", 
      "position", 
      "locationMarkerSubtype", 
      "markerText", 
      "numberOfReplies", 
      "isTargetForPlayer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__onStaticMarkerRemoved

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1058, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__setInFocusForPlayer

- Kind: method
- Signature: (self, oldTargetID, oldTargetType, newTargetID, newTargetType, oneShot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "oldTargetID", 
      "oldTargetType", 
      "newTargetID", 
      "newTargetType", 
      "oneShot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1086, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._getMarkerFromTargetID

- Kind: method
- Signature: (self, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin", 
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
    "first_line": 974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin.getMarkerSubtype

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin.getMarkerType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin", 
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
    "first_line": 954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin.getTargetIDFromMarkerID

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__adjustImpulse

- Kind: method
- Signature: (self, impulseDir, impulseValue, camera, impulsePosition, vehicleSensitivity, impulseReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__checkSections

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__constructComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__identifyVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible

- Kind: method
- Signature: (self, eMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__onArenaStarted

- Kind: method
- Signature: (self, period, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged

- Kind: method
- Signature: (self, isStatic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__setInitialControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__setupCtrls

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._readCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.activatePostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.ctrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.ctrlModeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.ctrls

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.deactivatePostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.enableDynamicCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.enableHullLock

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getAimingMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getAutorotation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getDeathReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getKillerVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getMarkerPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getTargeting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.handleAxisEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.handleMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isATSPG

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isAllowToSwitchPositionOrFPV

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isCameraDynamic

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isControlModeChangeAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isDualGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isFlashBangAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isGuiVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isHullLockEnabled

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isMagneticAimEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isObserverFPV

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isSPG

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isSniperStabilized

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isToControlModeSwitchEnabled

- Kind: method
- Signature: (cls, eMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isTwinGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.movingToRespawnBase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.notifyCameraChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onControlModeChanged

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onExplosionImpulse

- Kind: method
- Signature: (self, position, impulseValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onMinimapClicked

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onObserverControlModeChanged

- Kind: method
- Signature: (self, eMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onProjectileHit

- Kind: method
- Signature: (self, position, caliber, sensitivity, isOwnShot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onSpecificImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onVehicleCollision

- Kind: method
- Signature: (self, vehicle, impactVelocity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onVehicleDeath

- Kind: method
- Signature: (self, vehicle, exploded)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onVehicleShaken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.reloadDynamicSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.remoteCameraSender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.selectPlayer

- Kind: method
- Signature: (self, vehId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setAimingMode

- Kind: method
- Signature: (self, enable, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setAutorotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setForcedGuiControlMode

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setKillerVehicleID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setObservedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.showClientGunMarkers

- Kind: method
- Signature: (self, isShown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.showServerGunMarker

- Kind: method
- Signature: (self, isShown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.switchAutorotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.updateClientGunMarker

- Kind: method
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.updateDualAccGunMarker

- Kind: method
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.updateServerGunMarker

- Kind: method
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.updateShootingStatus

- Kind: method
- Signature: (self, canShoot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BINDING_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AIM_OFFSET", 
    "CLIENT_GUN_MARKER_DATA_PROVIDER", 
    "CLIENT_GUN_MARKER_STATE", 
    "CLIENT_SPG_GUN_MARKER_DATA_PROVIDER", 
    "CTRL_MODE_NAME", 
    "DUAL_ACC_GUN_MARKER_DATA_PROVIDER", 
    "DUAL_ACC_GUN_MARKER_STATE", 
    "GUN_MARKERS_FLAGS", 
    "MULTI_GUN_COLLISIONS", 
    "RANGE", 
    "SERVER_GUN_MARKER_DATA_PROVIDER", 
    "SERVER_GUN_MARKER_STATE", 
    "SERVER_SPG_GUN_MARKER_DATA_PROVIDER", 
    "SPG_SHOTS_INDICATOR_STATE", 
    "STRATEGIC_CAMERA", 
    "ZOOM_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_BaseAreaMarkerPlugin__checkReplayFeedback", 
    "_BaseAreaMarkerPlugin__clazz", 
    "_BaseAreaMarkerPlugin__markers", 
    "_BaseAreaMarkerPlugin__onVehicleStateUpdated", 
    "_getMarkerFromTargetID", 
    "_onReplyFeedbackReceived", 
    "createMarker", 
    "deleteMarker", 
    "getMarkerSubtype", 
    "getMarkerType", 
    "getTargetIDFromMarkerID", 
    "invokeMarker", 
    "markerSetDistance", 
    "markers", 
    "setActiveState", 
    "setAllMarkersActive", 
    "setMarkerActive", 
    "setMarkerBoundEnabled", 
    "setMarkerLocationOffset", 
    "setMarkerMatrix", 
    "setMarkerObjectInFocus", 
    "setMarkerRenderInfo", 
    "setMarkerReplied", 
    "setMarkerSticky", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin._BaseAreaMarkerPlugin__checkReplayFeedback

- Kind: method
- Signature: (self, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin", 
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
    "first_line": 1465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin._BaseAreaMarkerPlugin__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin._getMarkerFromTargetID

- Kind: method
- Signature: (self, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "markerType"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin._onReplyFeedbackReceived

- Kind: method
- Signature: (self, targetID, replierID, markerType, oldReplyCount, newReplyCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin", 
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
    "first_line": 1457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.createMarker

- Kind: method
- Signature: (self, uniqueID, targetID, symbol, matrixProvider, active, bcMarkerType, guiMarkerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "targetID", 
      "symbol", 
      "matrixProvider", 
      "active", 
      "bcMarkerType", 
      "guiMarkerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.deleteMarker

- Kind: method
- Signature: (self, uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.getMarkerSubtype

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.getMarkerType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.getTargetIDFromMarkerID

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.invokeMarker

- Kind: method
- Signature: (self, uniqueID, methodName, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "methodName"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1434, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.markerSetDistance

- Kind: method
- Signature: (self, uniqueID, distance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "distance"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.markers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setActiveState

- Kind: method
- Signature: (self, uniqueID, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setAllMarkersActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerActive

- Kind: method
- Signature: (self, uniqueID, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "active"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerBoundEnabled

- Kind: method
- Signature: (self, uniqueID, isBoundEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "isBoundEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerLocationOffset

- Kind: method
- Signature: (self, uniqueID, minYOffset, maxYOffset, distanceForMinYOffset, maxBoost, boostStart)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "minYOffset", 
      "maxYOffset", 
      "distanceForMinYOffset", 
      "maxBoost", 
      "boostStart"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerMatrix

- Kind: method
- Signature: (self, uniqueID, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "matrix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerObjectInFocus

- Kind: method
- Signature: (self, uniqueID, isBoundEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "isBoundEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerRenderInfo

- Kind: method
- Signature: (self, uniqueID, minScale, offset, innerOffset, cullDistance, boundsMinScale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "minScale", 
      "offset", 
      "innerOffset", 
      "cullDistance", 
      "boundsMinScale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerReplied

- Kind: method
- Signature: (self, uniqueID, isReplied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "isReplied"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerSticky

- Kind: method
- Signature: (self, uniqueID, isSticky)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "isSticky"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getActiveCommandID", 
    "getBoundCheckEnabled", 
    "getOwningTeam", 
    "setActiveCommandID", 
    "setBoundCheckEnabled", 
    "setOwningTeam"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.getActiveCommandID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.getBoundCheckEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.getOwningTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.setActiveCommandID

- Kind: method
- Signature: (self, commandID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "commandID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.setBoundCheckEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.setOwningTeam

- Kind: method
- Signature: (self, owningTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "owningTeam"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.CTRL_MODE_NAME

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.CallbackDataNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "APPLY_ZOOM", 
    "BW_CHAT2_REPLAY_ACTION_RECEIVED_CALLBACK", 
    "CLIENT_VEHICLE_STATE_GROUP", 
    "DYN_SQUAD_ACCEPT_ACTION_NAME", 
    "DYN_SQUAD_REJECT_ACTION_NAME", 
    "DYN_SQUAD_SEND_ACTION_NAME", 
    "GUN_DAMAGE_SOUND", 
    "HIDE_AUTO_AIM_MARKER", 
    "HIDE_BATTLE_HINT", 
    "HINT_CLOSE", 
    "HINT_COMPLETE", 
    "HINT_HIDE", 
    "HINT_ONHIDED", 
    "HINT_SHOW", 
    "MT_CONFIG_CALLBACK", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "SHOW_AUTO_AIM_MARKER", 
    "SHOW_BATTLE_HINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._checkNextState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._getMarkerFromTargetID

- Kind: method
- Signature: (self, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._onReplyFeedbackReceived

- Kind: method
- Signature: (self, targetID, replierID, markerType, oldReplyCount, newReplyCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._setActiveState

- Kind: method
- Signature: (self, marker, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._setMarkerReplied

- Kind: method
- Signature: (self, marker, isReplied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._setMarkerRepliesAndCheckState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._setMarkerReplyCount

- Kind: method
- Signature: (self, marker, replyCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.CommonMarkerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BASE", 
    "FRONTLINE_BASE", 
    "FRONTLINE_HEADQUARTER", 
    "FRONTLINE_WARNING", 
    "FRONTLINE_WAYPOINT", 
    "LOCATION", 
    "NORMAL", 
    "TARGET_POINT", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ControlModePlugin__onAimOffsetChanged", 
    "_ControlModePlugin__onCameraChanged", 
    "_ControlModePlugin__onKillCamModeStateChanged", 
    "_ControlModePlugin__updatePivotForMarkers", 
    "_aimOffset", 
    "guiSessionProvider", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin._ControlModePlugin__onAimOffsetChanged

- Kind: method
- Signature: (self, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin._ControlModePlugin__onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctrlMode", 
      "currentVehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin._ControlModePlugin__onKillCamModeStateChanged

- Kind: method
- Signature: (self, state, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin._ControlModePlugin__updatePivotForMarkers

- Kind: method
- Signature: (self, ctrlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.DeathCamEvent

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.DefaultMarkerSubType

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_EquipmentsMarkerPlugin__callbackIDs", 
    "_EquipmentsMarkerPlugin__clearCallback", 
    "_EquipmentsMarkerPlugin__defaultPostfix", 
    "_EquipmentsMarkerPlugin__finishTime", 
    "_EquipmentsMarkerPlugin__handleCallback", 
    "_EquipmentsMarkerPlugin__onEquipmentMarkerHide", 
    "_EquipmentsMarkerPlugin__onEquipmentMarkerShown", 
    "_EquipmentsMarkerPlugin__setCallback", 
    "_getMarkerLinkage", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__clearCallback

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__handleCallback

- Kind: method
- Signature: (self, item, markerID, finishTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "markerID", 
      "finishTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__onEquipmentMarkerHide

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__onEquipmentMarkerShown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "item", 
      "position", 
      "_", 
      "delay", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 836, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__setCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "item", 
      "markerID", 
      "finishTime", 
      "interval"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1.0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin._getMarkerLinkage

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "InvisibleFlags", 
    "_EventBusPlugin__handleGUIVisibility", 
    "_EventBusPlugin__handleMarkerVisibility", 
    "_EventBusPlugin__handlePbhActive", 
    "_EventBusPlugin__handlePbhInactive", 
    "_EventBusPlugin__handleShowExtendedInfo", 
    "_EventBusPlugin__setInvisibleFlag", 
    "_EventBusPlugin__state", 
    "_EventBusPlugin__updateVisibility", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__handleGUIVisibility

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__handleMarkerVisibility

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__handlePbhActive

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__handlePbhInactive

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__handleShowExtendedInfo

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__setInvisibleFlag

- Kind: method
- Signature: (self, value, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__updateVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin.start

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "BORDERLESS_SIZE", 
    "BRIGHTNESS_CORRECTION", 
    "COLOR_BLIND", 
    "COLOR_FILTER_IMAGES", 
    "COLOR_FILTER_INTENSITY", 
    "COLOR_FILTER_SETTING", 
    "COLOR_GRADING_TECHNIQUE", 
    "CONTRAST_CORRECTION", 
    "CUSTOM_AA_MODE", 
    "DECOR_LEVEL", 
    "DRR_AUTOSCALER_ENABLED", 
    "DYNAMIC_FOV_ENABLED", 
    "DYNAMIC_RENDERER", 
    "EFFECTS_QUALITY", 
    "FAR_PLANE", 
    "FLORA_QUALITY", 
    "FOV", 
    "GAMMA_SETTING", 
    "GRAPHICS_QUALITY_HD_SD", 
    "GRAPHICS_QUALITY_HD_SD_HIGH", 
    "GRAPHICS_SETTINGS_LIST", 
    "HAVOK_ENABLED", 
    "HAVOK_QUALITY", 
    "IGB_HARDWARE_ACCELERATION", 
    "INCREASE_EFFECTS_CONTRAST_ENABLED", 
    "INTERFACE_SCALE", 
    "IS_SD_QUALITY", 
    "LIGHTING_QUALITY", 
    "MONITOR", 
    "MOTION_BLUR_QUALITY", 
    "MSAA_QUALITY", 
    "NATIVE_RESOLUTION", 
    "OBJECT_LOD", 
    "POST_PROCESSING_QUALITY", 
    "PRESETS", 
    "QUALITY_PRESET", 
    "REFRESH_RATE", 
    "RENDER_PIPELINE", 
    "RENDER_PIPELINE_QUALITY", 
    "RESOLUTION", 
    "SATURATION_CORRECTON", 
    "SEMITRANSPARENT_LEAVES_ENABLED", 
    "SHADER_DEBUG", 
    "SHADOWS_QUALITY", 
    "SHOW_PREBATTLE_HIGHLIGHTS", 
    "SNIPER_MODE_EFFECTS_QUALITY", 
    "SNIPER_MODE_GRASS_ENABLED", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_MODE_TERRAIN_TESSELLATION_ENABLED", 
    "SPEEDTREE_QUALITY", 
    "TERRAIN_QUALITY", 
    "TERRAIN_TESSELLATION_ENABLED", 
    "TESSELLATION_SUPPORTED", 
    "TEXTURE_QUALITY", 
    "TRACK_PHYSICS_QUALITY", 
    "TRIPLE_BUFFERED", 
    "VEHICLE_DUST_ENABLED", 
    "VEHICLE_TRACES_ENABLED", 
    "VERTICAL_SYNC", 
    "VIDEO_MODE", 
    "VISIBILITY_TUNNEL", 
    "WATER_QUALITY", 
    "WINDOW_MODE", 
    "WINDOW_SIZE", 
    "getColorSettings", 
    "getCustomColorSettings", 
    "getScreenConstants", 
    "presets"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS.getColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS.getCustomColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS.getScreenConstants

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GameEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.updatePriorityChatCommand

- Kind: method
- Signature: (self, vehicleID, chatCommand, durationMS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.updateTriggeredChatCommands

- Kind: method
- Signature: (self, chatCommands, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_createCanvas", 
    "_setupPlugins", 
    "createMarker", 
    "destroyMarker", 
    "invokeMarker", 
    "setMarkerActive", 
    "setMarkerCullPlanarEnabled", 
    "setMarkerLocationOffset", 
    "setMarkerMatrix", 
    "setMarkerRenderInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager._createCanvas

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.createMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager", 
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
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.destroyMarker

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.invokeMarker

- Kind: method
- Signature: (self, markerID, *signature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.setMarkerActive

- Kind: method
- Signature: (self, markerID, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager", 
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
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.setMarkerCullPlanarEnabled

- Kind: method
- Signature: (self, markerID, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager", 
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
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.setMarkerLocationOffset

- Kind: method
- Signature: (self, markerID, minYOffset, maxYOffset, distanceForMinYOffset, maxBoost, boostStart)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager", 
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
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.setMarkerMatrix

- Kind: method
- Signature: (self, markerID, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager", 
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
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.setMarkerRenderInfo

- Kind: method
- Signature: (self, markerID, minScale, bounds, innerBounds, cullDistance, markerBoundsScale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "markerID", 
      "minScale", 
      "bounds", 
      "innerBounds", 
      "cullDistance", 
      "markerBoundsScale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1091, 
  "attribute_names": [
    "AIM_ZOOM", 
    "ATTACKREASON_ARTILLERYPROTECTION", 
    "ATTACKREASON_ARTILLERY_SECTOR", 
    "ATTACKREASON_BOMBERS", 
    "BATTLECOMMUNICATION_HINT_DESCRIPTION", 
    "BATTLECOMMUNICATION_HINT_PRESS", 
    "BATTLEENDWARNING_TEXT", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_W2GT_WARNING_GETTINGDATAERROR", 
    "BATTLEMESSENGER_W2GT_WARNING_NODATA", 
    "BATTLEPROGRESS_HINT_DESCRIPTION", 
    "BATTLEPROGRESS_HINT_NOBINDINGKEY", 
    "BATTLEPROGRESS_HINT_PRESS", 
    "BATTLE_NOTIFIER_LOSE", 
    "BATTLE_NOTIFIER_TIE", 
    "BATTLE_NOTIFIER_WIN", 
    "BOT_BOSS", 
    "BOT_ELITE", 
    "BURNOUT_HINT_ENGINEDAMAGED", 
    "BURNOUT_HINT_ENGINEDAMAGEWARNING", 
    "CHAT_EXAMPLE_AFFIRMATIVE", 
    "CHAT_EXAMPLE_ATTACK_ENEMY", 
    "CHAT_EXAMPLE_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_ATK", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_DEF", 
    "CHAT_EXAMPLE_ATTENTION_TO_CELL", 
    "CHAT_EXAMPLE_ATTENTION_TO_POSITION", 
    "CHAT_EXAMPLE_ENUM", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_EAST", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_WEST", 
    "CHAT_EXAMPLE_GOING_THERE", 
    "CHAT_EXAMPLE_HELP_ME", 
    "CHAT_EXAMPLE_HELP_ME_EX", 
    "CHAT_EXAMPLE_NEGATIVE", 
    "CHAT_EXAMPLE_OVERHEATED_GUN", 
    "CHAT_EXAMPLE_POSITIVE", 
    "CHAT_EXAMPLE_RELOADING_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_GUN", 
    "CHAT_EXAMPLE_RELOADING_READY", 
    "CHAT_EXAMPLE_RELOADING_READY_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_UNAVAILABLE", 
    "CHAT_EXAMPLE_SPG_AIM_AREA", 
    "CHAT_EXAMPLE_SUPPORTING_ALLY", 
    "CHAT_EXAMPLE_THANKS", 
    "CHAT_EXAMPLE_TURN_BACK", 
    "CHAT_SHORTCUTS_AFFIRMATIVE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ATTACKING_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_EMPTY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_RELOADING", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_CELL", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION_GRIDINFO", 
    "CHAT_SHORTCUTS_DEFENDING_BASE", 
    "CHAT_SHORTCUTS_DEFENDING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ENUM", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_EAST", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_WEST", 
    "CHAT_SHORTCUTS_GOING_THERE", 
    "CHAT_SHORTCUTS_GOING_THERE_GRIDINFO", 
    "CHAT_SHORTCUTS_HELP_ME", 
    "CHAT_SHORTCUTS_HELP_ME_EX", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_NEGATIVE", 
    "CHAT_SHORTCUTS_OVERHEATED_GUN", 
    "CHAT_SHORTCUTS_POSITIVE", 
    "CHAT_SHORTCUTS_RELOADING_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_GUN", 
    "CHAT_SHORTCUTS_RELOADING_READY", 
    "CHAT_SHORTCUTS_RELOADING_READY_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_UNAVAILABLE", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_EMPTY_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING_GRIDINFO", 
    "CHAT_SHORTCUTS_SUPPORTING_ALLY", 
    "CHAT_SHORTCUTS_THANKS", 
    "CHAT_SHORTCUTS_TURN_BACK", 
    "COLORSETTINGSTIPPANEL_BTNLABEL", 
    "COMMANDERCAM_HINT_DESCRIPTION", 
    "CONSUMABLES_PANEL_EQUIPMENT_COOLDOWNSECONDS", 
    "CONSUMABLES_PANEL_EQUIPMENT_TOOLTIP_EMPTY", 
    "COUNTRIBBONS_MULTISEPARATOR", 
    "CRUISE_CTRL_SPEEDMETRIC", 
    "DAMAGEINDICATOR_FRIENDLYFIRE_NODAMAGELABEL", 
    "DAMAGEINDICATOR_MULTIPLIER", 
    "DAMAGELOG_MULTIPLIER", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_CR", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_HE", 
    "DAMAGELOG_SHELLTYPE_HIGH_EXPLOSIVE", 
    "DAMAGELOG_SHELLTYPE_HOLLOW_CHARGE", 
    "DAMAGE_PANEL_CREW_COMMANDER_DESTROYED", 
    "DAMAGE_PANEL_CREW_COMMANDER_NORMAL", 
    "DAMAGE_PANEL_CREW_DRIVER_DESTROYED", 
    "DAMAGE_PANEL_CREW_DRIVER_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER1_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER2_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER1_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER2_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_NORMAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_NORMAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_NORMAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_ENGINE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_GUN_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_GUN_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_GUN_NORMAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_RADIO_NORMAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TRACK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_NORMAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_WHEEL_NORMAL", 
    "DANGER_ZONE_INDICATOR", 
    "DESTROYTIMER_LIFTOVER", 
    "DEVICES_AMMO_BAY", 
    "DEVICES_CHASSIS", 
    "DEVICES_ENGINE", 
    "DEVICES_FUEL_TANK", 
    "DEVICES_GUN", 
    "DEVICES_LEFT_TRACK", 
    "DEVICES_RADIO", 
    "DEVICES_RIGHT_TRACK", 
    "DEVICES_SURVEING_DEVICE", 
    "DEVICES_TRACK", 
    "DEVICES_TRACK_LEFT", 
    "DEVICES_TRACK_MAIN", 
    "DEVICES_TRACK_OUTER", 
    "DEVICES_TRACK_RIGHT", 
    "DEVICES_TURRET_ROTATOR", 
    "DEVICES_WHEEL", 
    "DEVMAPS_HINT_DESCRIPTION", 
    "DEVMAPS_HINT_PRESS", 
    "DEVMAPS_MAPINFO_INFO", 
    "DEVMAPS_MAPINFO_TEXT", 
    "DISTANCE_METERS", 
    "DYNAMICSQUAD_ALLY_ADD", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_CLAN", 
    "DYNAMICSQUAD_ALLY_ANONYMIZE

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.chat_example

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.chat_shortcuts

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.efficiencyribbons

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.getRewardWindowBtnLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.getRewardWindowDescText

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.getRewardWindowHeader

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.getRewardWindowSubHeader

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.siegeModeHint

- Kind: method
- Signature: (cls, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INVALID_COMMAND_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INVALID_MARKER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INVALID_MARKER_SUBTYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INVALID_TARGET_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_parentObj", 
    "fini", 
    "init", 
    "parentObj", 
    "reset", 
    "setAllMarkersActive", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.init

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.parentObj

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.setAllMarkersActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getMarkerSubtype", 
    "getPosition"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarker.getMarkerSubtype

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarker.getPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarkerSubType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ATTENTION_TO_MARKER_SUBTYPE", 
    "FLAG_POINT_SUBTYPE", 
    "GOING_TO_MARKER_SUBTYPE", 
    "NAVIGATION_POINT_SUBTYPE", 
    "PREBATTLE_WAYPOINT_SUBTYPE", 
    "SHOOTING_POINT_SUBTYPE", 
    "SPG_AIM_AREA_SUBTYPE", 
    "TARGET_DESIGNATOR_UNSPOTTED_MARKER_HIT", 
    "VEHICLE_SPOTPOINT_SUBTYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MARKERS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALLY", 
    "DEAD", 
    "ENEMY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MAX_DISTANCE_TEMP_STICKY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "destroy", 
    "getActiveCommandID", 
    "getIsReplied", 
    "getIsRepliedByPlayer", 
    "getIsSticky", 
    "getMarkerID", 
    "getReplyCount", 
    "getState", 
    "isActive", 
    "setActive", 
    "setIsReplied", 
    "setIsRepliedByPlayer", 
    "setIsSticky", 
    "setReplyCount", 
    "setState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.getActiveCommandID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.getIsReplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.getIsRepliedByPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.getIsSticky

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.getMarkerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.getReplyCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.setActive

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "active"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.setIsReplied

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.setIsRepliedByPlayer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.setIsSticky

- Kind: method
- Signature: (self, isSticky)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSticky"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.setReplyCount

- Kind: method
- Signature: (self, replyCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "replyCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._createMarkerWithMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._createMarkerWithPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._destroyMarker

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._invokeMarker

- Kind: method
- Signature: (self, markerID, function, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerActive

- Kind: method
- Signature: (self, markerID, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerBoundEnabled

- Kind: method
- Signature: (self, markerID, isBoundEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerLocationOffset

- Kind: method
- Signature: (self, markerID, minYOffset, maxYOffset, distanceForMinYOffset, maxBoost, boostStart)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerMatrix

- Kind: method
- Signature: (self, markerID, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerObjectInFocus

- Kind: method
- Signature: (self, markerID, isBoundEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerPlanarCullEnabled

- Kind: method
- Signature: (self, markerID, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerPosition

- Kind: method
- Signature: (self, markerID, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerRenderInfo

- Kind: method
- Signature: (self, markerID, minScale, offset, innerOffset, cullDistance, boundsMinScale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerSticky

- Kind: method
- Signature: (self, markerID, isSticky)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin.getMarkerSubtype

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin.getMarkerType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin.getTargetIDFromMarkerID

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin.invokeMarker

- Kind: method
- Signature: (self, markerID, function, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin.setVisibility

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerType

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerType.getEnumValueByName

- Kind: method
- Signature: (markerTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerType", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "applyPoint", 
    "applyToAxis", 
    "applyToOrigin", 
    "applyV4Point", 
    "applyVector", 
    "determinant", 
    "get", 
    "getElement", 
    "invert", 
    "invertOrthonormal", 
    "isMirrored", 
    "lookAt", 
    "orthogonalProjection", 
    "perspectiveProjection", 
    "pitch", 
    "postMultiply", 
    "preMultiply", 
    "roll", 
    "scale", 
    "set", 
    "setElement", 
    "setIdentity", 
    "setRotateX", 
    "setRotateY", 
    "setRotateYPR", 
    "setRotateZ", 
    "setScale", 
    "setTranslate", 
    "setZero", 
    "translation", 
    "yaw"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.applyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.applyToAxis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToAxis(self: Math.Matrix, arg0: int) -> Vector3\n\nThis method returns the axis represented by column n in the matrix.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.applyToOrigin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToOrigin(self: Math.Matrix) -> Vector3\n\nThis method returns the translation of the matrix.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.applyV4Point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4\n\nThis method transforms the passed in Vector4 by the matrix.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.applyVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.determinant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(self: Math.Matrix, arg0: int, arg1: int) -> float


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "get(self: Math.Matrix, arg0: int, arg1: int) -> float\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.getElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getElement(self: Math.Matrix, arg0: int, arg1: int) -> float\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invert(self: Math.Matrix) -> bool\n\nThis method sets the matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.invertOrthonormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invertOrthonormal(self: Math.Matrix) -> None\n\nThis method sets the orthonormal matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.lookAt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None\n\nThis method sets the matrix to a look-at matrix, useful as a view matrix.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.orthogonalProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to an orthogonal projection matrix.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.perspectiveProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to a perspective projection matrix.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.postMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the passed in matrix by the existing one.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.preMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the existing matrix by the passed in one.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.roll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method sets the matrix from a MatrixProvider.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setIdentity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIdentity(self: Math.Matrix) -> None\n\nThis method sets the matrix to the identity matrix.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setRotateX

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateX(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the X axis.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setRotateY

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateY(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Y axis.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setRotateYPR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a rotation matrix given yaw, pitch and roll.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setRotateZ

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateZ(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Z axis.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setScale(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a scaling matrix.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setTranslate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTranslate(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a translation matrix.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setZero(self: Math.Matrix) -> None\n\nThis method sets the matrix to all zeroes.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.translation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.RANDOM_BATTLE_BASE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ReplyStateForMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATE_STATE", 
    "NO_ACTION", 
    "REPLIED_ALLY_STATE", 
    "REPLIED_ME_STATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_SettingsPlugin__onScaleChanged", 
    "_SettingsPlugin__onSettingsChanged", 
    "_SettingsPlugin__setColorsSchemes", 
    "_additionalSettings", 
    "_overrides", 
    "_setMarkerSettings", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin._SettingsPlugin__onScaleChanged

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin._SettingsPlugin__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin._SettingsPlugin__setColorsSchemes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin._setMarkerSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notify"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin.start

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_TeamsOrControlsPointsPlugin__addActiveCommandsOnMarker", 
    "_TeamsOrControlsPointsPlugin__addBaseOrControlPointMarker", 
    "_TeamsOrControlsPointsPlugin__addControlPoints", 
    "_TeamsOrControlsPointsPlugin__addTeamBasePositions", 
    "_TeamsOrControlsPointsPlugin__clazz", 
    "_TeamsOrControlsPointsPlugin__makeMarkerSticky", 
    "_TeamsOrControlsPointsPlugin__onActionAddedToMarkerReceived", 
    "_TeamsOrControlsPointsPlugin__onRemoveCommandReceived", 
    "_TeamsOrControlsPointsPlugin__onTeamChanged", 
    "_TeamsOrControlsPointsPlugin__onVehicleStateUpdated", 
    "_TeamsOrControlsPointsPlugin__personalTeam", 
    "_TeamsOrControlsPointsPlugin__removeExistingMarkers", 
    "_TeamsOrControlsPointsPlugin__setInFocusForPlayer", 
    "_getMarkerFromTargetID", 
    "_getTerrainHeightAt", 
    "_markers", 
    "_restart", 
    "getMarkerSubtype", 
    "getMarkerType", 
    "getTargetIDFromMarkerID", 
    "setAllMarkersActive", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__addActiveCommandsOnMarker

- Kind: method
- Signature: (self, markerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__addBaseOrControlPointMarker

- Kind: method
- Signature: (self, owner, position, baseOrControlPointID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "owner", 
      "position", 
      "baseOrControlPointID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__addControlPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__addTeamBasePositions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__makeMarkerSticky

- Kind: method
- Signature: (self, targetID, setSticky)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "setSticky"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__onActionAddedToMarkerReceived

- Kind: method
- Signature: (self, senderID, commandID, markerType, uniqueBaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "senderID", 
      "commandID", 
      "markerType", 
      "uniqueBaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__onRemoveCommandReceived

- Kind: method
- Signature: (self, removeID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "removeID", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__onTeamChanged

- Kind: method
- Signature: (self, teamID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teamID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__removeExistingMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__setInFocusForPlayer

- Kind: method
- Signature: (self, oldTargetID, oldTargetType, newTargetID, newTargetType, oneShot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "oldTargetID", 
      "oldTargetType", 
      "newTargetID", 
      "newTargetType", 
      "oneShot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._getMarkerFromTargetID

- Kind: method
- Signature: (self, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin", 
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
    "first_line": 1183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._getTerrainHeightAt

- Kind: method
- Signature: (self, spaceID, x, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "spaceID", 
      "x", 
      "z"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._restart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin.getMarkerSubtype

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin.getMarkerType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin", 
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
    "first_line": 1160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin.getTargetIDFromMarkerID

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin.setAllMarkersActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 1134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VEHICLE_VIEW_STATE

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "OPTIONS", 
    "_VehicleMarkerSetting__getMarkerSettings", 
    "_get", 
    "_set", 
    "getDefaultValue", 
    "pack"
  ], 
  "bases": [
    "account_helpers.settings_core.options.StorageAccountSetting"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting._VehicleMarkerSetting__getMarkerSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forcePackingHP"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 1660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting._get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 1657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting._set

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting.getDefaultValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 1643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 1646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_VehicleMarkerTargetPlugin__addAutoAimMarker", 
    "_VehicleMarkerTargetPlugin__addMarkerToPool", 
    "_VehicleMarkerTargetPlugin__altMarker", 
    "_VehicleMarkerTargetPlugin__arenaDP", 
    "_VehicleMarkerTargetPlugin__baseMarker", 
    "_VehicleMarkerTargetPlugin__markerAltAimMarker2D", 
    "_VehicleMarkerTargetPlugin__markerBaseAimMarker2D", 
    "_VehicleMarkerTargetPlugin__markerType", 
    "_VehicleMarkerTargetPlugin__onSettingsChanged", 
    "_VehicleMarkerTargetPlugin__onVehicleStateUpdated", 
    "_VehicleMarkerTargetPlugin__showExtendedInfo", 
    "_addMarker", 
    "_clazz", 
    "_destroyVehicleMarker", 
    "_handleAutoAimMarker", 
    "_hideAllMarkers", 
    "_hideVehicleMarker", 
    "_markers", 
    "_markersStates", 
    "_onVehicleMarkerAdded", 
    "_showExtendedInfo", 
    "_vehicleID", 
    "onVehicleFeedbackReceived", 
    "onVehicleMarkerAdded", 
    "onVehicleMarkerRemoved", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._VehicleMarkerTargetPlugin__addAutoAimMarker

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._VehicleMarkerTargetPlugin__addMarkerToPool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "vProxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._VehicleMarkerTargetPlugin__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._VehicleMarkerTargetPlugin__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._VehicleMarkerTargetPlugin__showExtendedInfo

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._addMarker

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 685, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._destroyVehicleMarker

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._handleAutoAimMarker

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._hideAllMarkers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "clearVehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._hideVehicleMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "clearVehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._onVehicleMarkerAdded

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin.onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "vehicleID", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin.onVehicleMarkerAdded

- Kind: method
- Signature: (self, _, vInfo, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "vInfo", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin.onVehicleMarkerRemoved

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPluginReplayPlaying

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPluginReplayRecording

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_handleAutoAimMarker"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPluginReplayRecording._handleAutoAimMarker

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPluginReplayRecording", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BROADCAST_BATTLE_MESSAGE", 
    "BROADCAST_UNIT_MESSAGE", 
    "CUSTOM_ACTION_ID", 
    "DEINIT_BATTLE_CHAT", 
    "DEINIT_UNIT_CHAT", 
    "ENTER_VOIP_CHANNEL", 
    "FIND_USERS_BY_NAME", 
    "GET_VOIP_CREDENTIALS", 
    "INIT_BATTLE_CHAT", 
    "INIT_UNIT_CHAT", 
    "LEAVE_VOIP_CHANNEL", 
    "LOG_VIVOX_LOGIN", 
    "ON_BATTLE_MESSAGE_BROADCAST", 
    "ON_UNIT_MESSAGE_BROADCAST", 
    "REINIT_BATTLE_CHAT", 
    "RESPONSE_FAILURE", 
    "RESPONSE_SUCCESS", 
    "_ADMIN_COMMAND_START_ID", 
    "_BATTLE_ACTION_END_ID", 
    "_BATTLE_ACTION_START_ID", 
    "_BATTLE_CHAT_COMMAND_START_ID", 
    "_UNIT_ACTION_END_ID", 
    "_UNIT_ACTION_START_ID", 
    "_UNIT_COMMAND_START_ID", 
    "adminChatCommandFromActionID", 
    "battleChatCommandFromActionID", 
    "getActionName", 
    "isBattleChatAction", 
    "isChatActionSusceptibleToBan", 
    "isRateLimitedBroadcastFromClient", 
    "isUnitChatAction", 
    "unitChatCommandFromActionID"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.adminChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.battleChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.getActionName

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.isBattleChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.isChatActionSusceptibleToBan

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.isRateLimitedBroadcastFromClient

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.isUnitChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.unitChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._AREA_STATIC_MARKER_DEFAULT_CREATED_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._BASE_MARKER_MIN_SCALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._EQUIPMENT_DEFAULT_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._EQUIPMENT_DELAY_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._EVENT_ID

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._STATIC_MARKER_CULL_DISTANCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._STATIC_MARKER_MIN_SCALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._logger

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.defaultdict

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.g_locationPointManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "_LocationPointManager__activeLocationMarkerID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_LocationPointManager__markedAreas", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_CallbackDelayer__callbacks", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_LocationPointManager__visualisationData", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_LocationPointManager__resources", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "battleground.location_point_manager.LocationPointManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.g_playerEvents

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.getUniqueTeamOrControlPointID

- Kind: function
- Signature: (baseTeamID, baseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "baseTeamID", 
      "baseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_commands_consts.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callback"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/stricted_loading.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.nextTick

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.partial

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.round_py2_style

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.viewitems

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.viewvalues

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

- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarker.getBCMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarker.getTargetID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarker — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__checkMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__makeMarkerSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__onArenaPeriodBattleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__onArenaPeriodChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__onStaticMarkerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__onStaticMarkerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__setInFocusForPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._getMarkerFromTargetID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin.getMarkerSubtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin.getMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin.getTargetIDFromMarkerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__adjustImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__checkSections (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__constructComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__identifyVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__onArenaStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__onRecreateDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__setInitialControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__setupCtrls (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._readCfg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.activatePostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.deactivatePostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.enableDynamicCamera (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.enableHullLock (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getAimingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getDeathReason (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getDesiredShotPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getKillerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getMarkerPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getTargeting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.handleAxisEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.handleKeyEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.handleMouseEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isAllowToSwitchPositionOrFPV (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isCameraDynamic (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isControlModeChangeAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isHullLockEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isSniperStabilized (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isToControlModeSwitchEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.notifyCameraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onControlModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onExplosionImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onObserverControlModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onProjectileHit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onSpecificImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onVehicleCollision (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onVehicleDeath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onVehicleShaken (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.prerequisites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.reloadDynamicSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.selectPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setAimingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setForcedGuiControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setGUIVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setKillerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setObservedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.showClientGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.showServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.switchAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.updateClientGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.updateDualAccGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.updateServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.updateShootingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.ctrl (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.ctrlModeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.ctrls (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isATSPG (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isDetached (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isDualGun (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isFlashBangAllowed (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isGuiVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isMagneticAimEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isObserverFPV (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isSPG (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isTwinGun (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.remoteCameraSender (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — INHERITS → components_base.component_controller.ComponentController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BINDING_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin._BaseAreaMarkerPlugin__checkReplayFeedback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin._BaseAreaMarkerPlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin._getMarkerFromTargetID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin._onReplyFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.createMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.deleteMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.getMarkerSubtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.getMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.getTargetIDFromMarkerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.invokeMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.markerSetDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setAllMarkersActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerBoundEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerLocationOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerObjectInFocus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerRenderInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerReplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.markers (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.getActiveCommandID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.getBoundCheckEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.getOwningTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.setActiveCommandID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.setBoundCheckEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.setOwningTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.CallbackDataNames — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._checkNextState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._getMarkerFromTargetID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._onReplyFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._setMarkerReplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._setMarkerRepliesAndCheckState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._setMarkerReplyCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent — INHERITS → gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.CommonMarkerType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin._ControlModePlugin__onAimOffsetChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin._ControlModePlugin__onCameraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin._ControlModePlugin__onKillCamModeStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin._ControlModePlugin__updatePivotForMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.DeathCamEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.DefaultMarkerSubType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__clearCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__handleCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__onEquipmentMarkerHide (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__onEquipmentMarkerShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__setCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin._getMarkerLinkage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__handleGUIVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__handleMarkerVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__handlePbhActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__handlePbhInactive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__handleShowExtendedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__setInvisibleFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__updateVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS.getColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS.getScreenConstants (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager._createCanvas (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager._setupPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.createMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.destroyMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.invokeMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.setMarkerActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.setMarkerCullPlanarEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.setMarkerLocationOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.setMarkerRenderInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.chat_example (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.chat_shortcuts (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.efficiencyribbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.getRewardWindowBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.getRewardWindowDescText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.getRewardWindowHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.getRewardWindowSubHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.siegeModeHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.setAllMarkersActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.parentObj (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarkerSubType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarker.getMarkerSubtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarker.getPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarker — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MARKERS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._createMarkerWithMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._createMarkerWithPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._destroyMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._invokeMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerBoundEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerLocationOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerObjectInFocus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerPlanarCullEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerRenderInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin.getMarkerSubtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin.getMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin.getTargetIDFromMarkerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin.invokeMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin.setVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin — INHERITS → gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerType — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerType.getEnumValueByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.getActiveCommandID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.getIsReplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.getIsRepliedByPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.getIsSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.getMarkerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.getReplyCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.setIsReplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.setIsRepliedByPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.setIsSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.setReplyCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.setState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.applyPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.applyToAxis (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.applyToOrigin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.applyV4Point (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.applyVector (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.getElement (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.invert (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.invertOrthonormal (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.lookAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.orthogonalProjection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.perspectiveProjection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.postMultiply (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.preMultiply (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.set (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setElement (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setIdentity (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setRotateX (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setRotateY (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setRotateYPR (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setRotateZ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setTranslate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setZero (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.determinant (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.isMirrored (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.pitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.roll (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.scale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.translation (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.yaw (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ReplyStateForMarker — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin._SettingsPlugin__onScaleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin._SettingsPlugin__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin._SettingsPlugin__setColorsSchemes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin._setMarkerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__addActiveCommandsOnMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__addBaseOrControlPointMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__addControlPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__addTeamBasePositions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__makeMarkerSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__onActionAddedToMarkerReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__onRemoveCommandReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__onTeamChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__removeExistingMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__setInFocusForPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._getMarkerFromTargetID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._getTerrainHeightAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._restart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin.getMarkerSubtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin.getMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin.getTargetIDFromMarkerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin.setAllMarkersActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting._VehicleMarkerSetting__getMarkerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting._get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting._set (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting.getDefaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting.pack (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting — INHERITS → account_helpers.settings_core.options.StorageAccountSetting (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPluginReplayPlaying — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPluginReplayRecording — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPluginReplayRecording._handleAutoAimMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPluginReplayRecording — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._VehicleMarkerTargetPlugin__addAutoAimMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._VehicleMarkerTargetPlugin__addMarkerToPool (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._VehicleMarkerTargetPlugin__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._VehicleMarkerTargetPlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._VehicleMarkerTargetPlugin__showExtendedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._addMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._destroyVehicleMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._handleAutoAimMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._hideAllMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._hideVehicleMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._onVehicleMarkerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin.onVehicleFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin.onVehicleMarkerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin.onVehicleMarkerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.getActionName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.isBattleChatAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.isUnitChatAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._EVENT_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins — EXPOSES_RUNTIME_INSTANCE → battleground.location_point_manager.LocationPointManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins — IMPORTS → AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins — IMPORTS → Math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins — IMPORTS → constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins — IMPORTS → gui.Scaleform.daapi.view.battle.shared.markers2d.markers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins — IMPORTS → gui.Scaleform.daapi.view.battle.shared.markers2d.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins — IMPORTS → gui.doc_loaders.GuiColorsLoader (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:07Z | runtime_introspection | Read-only REPL inventory: 441 symbols and 438 relationships.
