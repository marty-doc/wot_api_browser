# gui.hangar_cameras.hangar_camera_idle runtime API

- Module: gui.hangar_cameras.hangar_camera_idle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:39Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### gui.hangar_cameras.hangar_camera_idle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "CameraRelatedEvents", 
    "EVENT_BUS_SCOPE", 
    "GAME", 
    "HangarCameraIdle", 
    "HangarCameraSettingsListener", 
    "Math", 
    "TimeDeltaMeter", 
    "g_eventBus", 
    "math", 
    "math_utils", 
    "settings"
  ]
}

### gui.hangar_cameras.hangar_camera_idle.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### gui.hangar_cameras.hangar_camera_idle.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.hangar_cameras.hangar_camera_idle.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.hangar_cameras.hangar_camera_idle.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.CameraRelatedEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.hangar_cameras.hangar_camera_idle.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_cameras.hangar_camera_idle.GAME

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

### gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "IdleParams", 
    "MAX_DT", 
    "TIME_OUT", 
    "_HangarCameraIdle__easeOutValue", 
    "_HangarCameraIdle__getHangarCamPeriodSetting", 
    "_HangarCameraIdle__onCameraForceDisable", 
    "_HangarCameraIdle__setCameraParams", 
    "_HangarCameraIdle__setStartParams", 
    "_HangarCameraIdle__sinValue", 
    "_HangarCameraIdle__startCameraIdle", 
    "_HangarCameraIdle__stopCameraIdle", 
    "_HangarCameraIdle__updateEasingOut", 
    "_HangarCameraIdle__updateIdleMovement", 
    "_HangarCameraIdle__updateValue", 
    "_onHangarCamPeriodChanged", 
    "activate", 
    "deactivate", 
    "destroy", 
    "initialize", 
    "isActive", 
    "setStartDelay"
  ], 
  "bases": [
    "gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener", 
    "helpers.CallbackDelayer.CallbackDelayer", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._HangarCameraIdle__easeOutValue

- Kind: method
- Signature: (self, startSpeed, prevValue, dt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "startSpeed", 
      "prevValue", 
      "dt"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._HangarCameraIdle__getHangarCamPeriodSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._HangarCameraIdle__onCameraForceDisable

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._HangarCameraIdle__setCameraParams

- Kind: method
- Signature: (self, yaw, pitch, dist)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "yaw", 
      "pitch", 
      "dist"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._HangarCameraIdle__setStartParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._HangarCameraIdle__sinValue

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._HangarCameraIdle__startCameraIdle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._HangarCameraIdle__stopCameraIdle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._HangarCameraIdle__updateEasingOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._HangarCameraIdle__updateIdleMovement

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._HangarCameraIdle__updateValue

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._onHangarCamPeriodChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle.initialize

- Kind: method
- Signature: (self, easingInTime, pitchParams, distParams, yawPeriod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "easingInTime", 
      "pitchParams", 
      "distParams", 
      "yawPeriod"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle.setStartDelay

- Kind: method
- Signature: (self, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delay"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_idle.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_HangarCameraSettingsListener__onSettingsChanged", 
    "_activate", 
    "_deactivate", 
    "destroy", 
    "registerSettingHandler", 
    "settingsCore", 
    "unregisterSettingsHandler"
  ], 
  "bases": [
    "gui.hangar_cameras.hangar_space_listener.HangarSpaceListener"
  ]
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener._HangarCameraSettingsListener__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_settings_listener.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener._activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_settings_listener.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener._deactivate

- Kind: method
- Signature: (self, inited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inited"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_settings_listener.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_settings_listener.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener.registerSettingHandler

- Kind: method
- Signature: (self, setting, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "setting", 
      "handler"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_settings_listener.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener.unregisterSettingsHandler

- Kind: method
- Signature: (self, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setting"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_settings_listener.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_idle.TimeDeltaMeter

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

### gui.hangar_cameras.hangar_camera_idle.TimeDeltaMeter.measureDeltaTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_idle.TimeDeltaMeter", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.hangar_cameras.hangar_camera_idle.CallbackDelayer — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.CallbackDelayer — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.CallbackDelayer — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.CallbackDelayer — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.CallbackDelayer.destroy (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.CallbackDelayer — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.CallbackDelayer — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_idle.CameraRelatedEvents — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_idle.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_idle.GAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._HangarCameraIdle__easeOutValue (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._HangarCameraIdle__getHangarCamPeriodSetting (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._HangarCameraIdle__onCameraForceDisable (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._HangarCameraIdle__setCameraParams (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._HangarCameraIdle__setStartParams (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._HangarCameraIdle__sinValue (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._HangarCameraIdle__startCameraIdle (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._HangarCameraIdle__stopCameraIdle (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._HangarCameraIdle__updateEasingOut (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._HangarCameraIdle__updateIdleMovement (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._HangarCameraIdle__updateValue (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle._onHangarCamPeriodChanged (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle.activate (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle.deactivate (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle.destroy (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle.initialize (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle.isActive (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle.setStartDelay (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle — INHERITS → gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraIdle — INHERITS → helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener._HangarCameraSettingsListener__onSettingsChanged (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener._activate (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener._deactivate (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener.destroy (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener.registerSettingHandler (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener.unregisterSettingsHandler (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.HangarCameraSettingsListener — INHERITS → gui.hangar_cameras.hangar_space_listener.HangarSpaceListener (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_idle.TimeDeltaMeter — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_idle.TimeDeltaMeter.measureDeltaTime (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_idle.TimeDeltaMeter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_idle — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_idle — IMPORTS → Math (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_idle — IMPORTS → gui.hangar_cam_settings (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_idle — IMPORTS → math (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_idle — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:39Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 45 relationships.
