# gui.battle_control.controllers.crosshair_proxy runtime API

- Module: gui.battle_control.controllers.crosshair_proxy
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:12Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.crosshair_proxy

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattleReplay", 
    "CROSSHAIR_VIEW_ID", 
    "CrosshairDataProxy", 
    "Event", 
    "GUI", 
    "GunMarkersSetInfo", 
    "IBattleController", 
    "ISettingsCore", 
    "STRATEGIC_CAMERA_ID", 
    "_BINDING_ID", 
    "_CTRL_MODE", 
    "_CTRL_MODE_TO_VIEW_ID", 
    "_GUN_MARKERS_SET_IDS", 
    "_MARKER_FLAG", 
    "_MARKER_TYPE", 
    "_STRATEGIC_CAMERA", 
    "_STRATEGIC_CAMERA_TO_ID", 
    "absolute_import", 
    "aih_constants", 
    "aih_global_binding", 
    "decimal_round", 
    "dependency", 
    "division", 
    "getCrosshairViewIDByCtrlMode"
  ]
}

### gui.battle_control.controllers.crosshair_proxy.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.crosshair_proxy.CROSSHAIR_VIEW_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ARCADE", 
    "POSTMORTEM", 
    "SNIPER", 
    "STRATEGIC", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    "_CrosshairDataProxy__calculatePosition", 
    "_CrosshairDataProxy__calculateSize", 
    "_CrosshairDataProxy__ctrlMode", 
    "_CrosshairDataProxy__eManager", 
    "_CrosshairDataProxy__height", 
    "_CrosshairDataProxy__isArenaStarted", 
    "_CrosshairDataProxy__multiGunCollisions", 
    "_CrosshairDataProxy__offset", 
    "_CrosshairDataProxy__onAimOffsetChanged", 
    "_CrosshairDataProxy__onAvatarControlModeChanged", 
    "_CrosshairDataProxy__onClientGunMarkerStateChanged", 
    "_CrosshairDataProxy__onGunMarkersSetChanged", 
    "_CrosshairDataProxy__onMultiGunCollisionsUpdated", 
    "_CrosshairDataProxy__onSPGShotsIndicatorStateChanged", 
    "_CrosshairDataProxy__onScaleFactorChanged", 
    "_CrosshairDataProxy__onServerGunMarkerStateChanged", 
    "_CrosshairDataProxy__onStrategicCameraChanged", 
    "_CrosshairDataProxy__onZoomFactorChanged", 
    "_CrosshairDataProxy__positionX", 
    "_CrosshairDataProxy__positionY", 
    "_CrosshairDataProxy__scale", 
    "_CrosshairDataProxy__setGunMarkerState", 
    "_CrosshairDataProxy__spgShotsIndicatorState", 
    "_CrosshairDataProxy__strategicCameraID", 
    "_CrosshairDataProxy__viewID", 
    "_CrosshairDataProxy__width", 
    "_CrosshairDataProxy__zoomFactor", 
    "getControllerID", 
    "getDisaredPosition", 
    "getGunMarkersSetInfo", 
    "getMultiGunCollisions", 
    "getOffset", 
    "getPosition", 
    "getSPGShotsIndicatorState", 
    "getScaleFactor", 
    "getScaledPosition", 
    "getSize", 
    "getStrategicCameraID", 
    "getViewID", 
    "getZoomFactor", 
    "onCrosshairOffsetChanged", 
    "onCrosshairPositionChanged", 
    "onCrosshairScaleChanged", 
    "onCrosshairSizeChanged", 
    "onCrosshairViewChanged", 
    "onCrosshairZoomFactorChanged", 
    "onGunMarkerStateChanged", 
    "onGunMarkersSetChanged", 
    "onMultiGunCollisionsUpdated", 
    "onSPGShotsIndicatorStateChanged", 
    "onStrategicCameraChanged", 
    "settingsCore", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__calculatePosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notify"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__calculateSize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notify"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__onAimOffsetChanged

- Kind: method
- Signature: (self, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offset"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__onAvatarControlModeChanged

- Kind: method
- Signature: (self, ctrlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__onClientGunMarkerStateChanged

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__onGunMarkersSetChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__onMultiGunCollisionsUpdated

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__onSPGShotsIndicatorStateChanged

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__onScaleFactorChanged

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__onServerGunMarkerStateChanged

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__onStrategicCameraChanged

- Kind: method
- Signature: (self, camera)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "camera"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__onZoomFactorChanged

- Kind: method
- Signature: (self, zoomFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoomFactor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__setGunMarkerState

- Kind: method
- Signature: (self, markerType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerType", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getDisaredPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getGunMarkersSetInfo

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getMultiGunCollisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getOffset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getSPGShotsIndicatorState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getScaleFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getScaledPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getStrategicCameraID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getViewID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getZoomFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.GunMarkersSetInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_GunMarkersSetInfo__gunMarkersFlags", 
    "_GunMarkersSetInfo__isFlagActivated", 
    "clientMarkerDataProvider", 
    "clientSPGMarkerDataProvider", 
    "dualAccMarkerDataProvider", 
    "isArtyHitActivated", 
    "isClientMarkerActivated", 
    "isEnabledInVideoMode", 
    "isServerMarkerActivated", 
    "serverMarkerDataProvider", 
    "serverSPGMarkerDataProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.crosshair_proxy.GunMarkersSetInfo._GunMarkersSetInfo__isFlagActivated

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.GunMarkersSetInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.GunMarkersSetInfo.isArtyHitActivated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.GunMarkersSetInfo"
}

### gui.battle_control.controllers.crosshair_proxy.GunMarkersSetInfo.isClientMarkerActivated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.GunMarkersSetInfo"
}

### gui.battle_control.controllers.crosshair_proxy.GunMarkersSetInfo.isEnabledInVideoMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.GunMarkersSetInfo"
}

### gui.battle_control.controllers.crosshair_proxy.GunMarkersSetInfo.isServerMarkerActivated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.GunMarkersSetInfo"
}

### gui.battle_control.controllers.crosshair_proxy.IBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.crosshair_proxy.IBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.ISettingsCore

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

### gui.battle_control.controllers.crosshair_proxy.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.ISettingsCore", 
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

### gui.battle_control.controllers.crosshair_proxy.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.ISettingsCore", 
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

### gui.battle_control.controllers.crosshair_proxy.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.ISettingsCore", 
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

### gui.battle_control.controllers.crosshair_proxy.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.ISettingsCore", 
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

### gui.battle_control.controllers.crosshair_proxy.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.ISettingsCore", 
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

### gui.battle_control.controllers.crosshair_proxy.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.ISettingsCore", 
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

### gui.battle_control.controllers.crosshair_proxy.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.ISettingsCore", 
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

### gui.battle_control.controllers.crosshair_proxy.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.ISettingsCore", 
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

### gui.battle_control.controllers.crosshair_proxy.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.ISettingsCore", 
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

### gui.battle_control.controllers.crosshair_proxy.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.ISettingsCore", 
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

### gui.battle_control.controllers.crosshair_proxy.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.ISettingsCore"
}

### gui.battle_control.controllers.crosshair_proxy.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.ISettingsCore"
}

### gui.battle_control.controllers.crosshair_proxy.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.ISettingsCore", 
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

### gui.battle_control.controllers.crosshair_proxy.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.ISettingsCore"
}

### gui.battle_control.controllers.crosshair_proxy.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.ISettingsCore", 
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

### gui.battle_control.controllers.crosshair_proxy.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.ISettingsCore", 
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

### gui.battle_control.controllers.crosshair_proxy.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.ISettingsCore", 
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

### gui.battle_control.controllers.crosshair_proxy.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.ISettingsCore"
}

### gui.battle_control.controllers.crosshair_proxy.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.ISettingsCore", 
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

### gui.battle_control.controllers.crosshair_proxy.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.ISettingsCore"
}

### gui.battle_control.controllers.crosshair_proxy.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.crosshair_proxy.ISettingsCore", 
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

### gui.battle_control.controllers.crosshair_proxy.STRATEGIC_CAMERA_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "AERIAL", 
    "TRAJECTORY", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.crosshair_proxy._BINDING_ID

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

### gui.battle_control.controllers.crosshair_proxy._CTRL_MODE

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

### gui.battle_control.controllers.crosshair_proxy._MARKER_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ARTY_HIT_ENABLED", 
    "CLIENT_MODE_ENABLED", 
    "CONTROL_ENABLED", 
    "SERVER_MODE_ENABLED", 
    "UNDEFINED", 
    "VIDEO_MODE_ENABLED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### gui.battle_control.controllers.crosshair_proxy._MARKER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CLIENT", 
    "DUAL_ACC", 
    "SERVER", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### gui.battle_control.controllers.crosshair_proxy._STRATEGIC_CAMERA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "AERIAL", 
    "DEFAULT", 
    "TRAJECTORY"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### gui.battle_control.controllers.crosshair_proxy.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "number", 
      "precision", 
      "rounding"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "ROUND_HALF_UP"
    ], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.crosshair_proxy.getCrosshairViewIDByCtrlMode

- Kind: function
- Signature: (ctrlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ctrlMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/crosshair_proxy.py", 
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

- gui.battle_control.controllers.crosshair_proxy.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.crosshair_proxy.CROSSHAIR_VIEW_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__calculatePosition (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__calculateSize (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__onAimOffsetChanged (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__onAvatarControlModeChanged (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__onClientGunMarkerStateChanged (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__onGunMarkersSetChanged (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__onMultiGunCollisionsUpdated (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__onSPGShotsIndicatorStateChanged (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__onScaleFactorChanged (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__onServerGunMarkerStateChanged (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__onStrategicCameraChanged (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__onZoomFactorChanged (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy._CrosshairDataProxy__setGunMarkerState (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getDisaredPosition (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getGunMarkersSetInfo (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getMultiGunCollisions (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getOffset (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getPosition (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getSPGShotsIndicatorState (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getScaleFactor (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getScaledPosition (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getSize (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getStrategicCameraID (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getViewID (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.getZoomFactor (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.startControl (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.CrosshairDataProxy — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.crosshair_proxy.GunMarkersSetInfo — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.GunMarkersSetInfo._GunMarkersSetInfo__isFlagActivated (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.GunMarkersSetInfo — DECLARES_PROPERTY → gui.battle_control.controllers.crosshair_proxy.GunMarkersSetInfo.isArtyHitActivated (Runtime property descriptor)
- gui.battle_control.controllers.crosshair_proxy.GunMarkersSetInfo — DECLARES_PROPERTY → gui.battle_control.controllers.crosshair_proxy.GunMarkersSetInfo.isClientMarkerActivated (Runtime property descriptor)
- gui.battle_control.controllers.crosshair_proxy.GunMarkersSetInfo — DECLARES_PROPERTY → gui.battle_control.controllers.crosshair_proxy.GunMarkersSetInfo.isEnabledInVideoMode (Runtime property descriptor)
- gui.battle_control.controllers.crosshair_proxy.GunMarkersSetInfo — DECLARES_PROPERTY → gui.battle_control.controllers.crosshair_proxy.GunMarkersSetInfo.isServerMarkerActivated (Runtime property descriptor)
- gui.battle_control.controllers.crosshair_proxy.GunMarkersSetInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.crosshair_proxy.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.IBattleController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.crosshair_proxy.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.ISettingsCore.applySetting (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.ISettingsCore.applySettings (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.ISettingsCore.clear (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.ISettingsCore.fini (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.ISettingsCore.getSetting (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.ISettingsCore.init (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.ISettingsCore.packSettings (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.crosshair_proxy.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.crosshair_proxy.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.crosshair_proxy.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.battle_control.controllers.crosshair_proxy.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.crosshair_proxy.ISettingsCore.isReady (Runtime property descriptor)
- gui.battle_control.controllers.crosshair_proxy.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.crosshair_proxy.ISettingsCore.options (Runtime property descriptor)
- gui.battle_control.controllers.crosshair_proxy.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.crosshair_proxy.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.battle_control.controllers.crosshair_proxy.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.crosshair_proxy.ISettingsCore.storages (Runtime property descriptor)
- gui.battle_control.controllers.crosshair_proxy.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.crosshair_proxy.STRATEGIC_CAMERA_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.crosshair_proxy._BINDING_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.crosshair_proxy._CTRL_MODE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.crosshair_proxy._MARKER_FLAG — INHERITS → __builtin__.int (Runtime class __bases__)
- gui.battle_control.controllers.crosshair_proxy._MARKER_TYPE — INHERITS → __builtin__.int (Runtime class __bases__)
- gui.battle_control.controllers.crosshair_proxy._STRATEGIC_CAMERA — INHERITS → __builtin__.int (Runtime class __bases__)
- gui.battle_control.controllers.crosshair_proxy — IMPORTS → AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- gui.battle_control.controllers.crosshair_proxy — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.crosshair_proxy — IMPORTS → Event (Runtime module namespace reference)
- gui.battle_control.controllers.crosshair_proxy — IMPORTS → GUI (Runtime module namespace reference)
- gui.battle_control.controllers.crosshair_proxy — IMPORTS → aih_constants (Runtime module namespace reference)
- gui.battle_control.controllers.crosshair_proxy — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:12Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 75 relationships.
