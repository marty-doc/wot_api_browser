# gui.hangar_cameras.hangar_camera_parallax runtime API

- Module: gui.hangar_cameras.hangar_camera_parallax
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:39Z
- Symbols: 69
- Resources: 0

## Runtime symbols

### gui.hangar_cameras.hangar_camera_parallax

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "CameraRelatedEvents", 
    "EVENT_BUS_SCOPE", 
    "GAME", 
    "GUI", 
    "HangarCameraParallax", 
    "ISettingsCore", 
    "Keys", 
    "Math", 
    "TimeDeltaMeter", 
    "Waiting", 
    "Windowing", 
    "cubicEasing", 
    "dependency", 
    "g_eventBus", 
    "g_keyEventHandlers", 
    "linearEasing", 
    "math_utils"
  ]
}

### gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer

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

### gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer", 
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

### gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer", 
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

### gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer", 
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

### gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer", 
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

### gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer", 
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

### gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer", 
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

### gui.hangar_cameras.hangar_camera_parallax.CameraRelatedEvents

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

### gui.hangar_cameras.hangar_camera_parallax.EVENT_BUS_SCOPE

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

### gui.hangar_cameras.hangar_camera_parallax.GAME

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

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR_POSITION_CLAMP_VALUE", 
    "MAX_DT", 
    "_HangarCameraParallax__checkToSkipUpdate", 
    "_HangarCameraParallax__getClampedCursor", 
    "_HangarCameraParallax__handleIdleCameraActivation", 
    "_HangarCameraParallax__handleKeyEvent", 
    "_HangarCameraParallax__onForceDisable", 
    "_HangarCameraParallax__onSettingsChanged", 
    "_HangarCameraParallax__update", 
    "activate", 
    "deactivate", 
    "destroy", 
    "initialize", 
    "isActive", 
    "onWindowAccessibilityChanged", 
    "setEnabled", 
    "settingsCore"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__checkToSkipUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__getClampedCursor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__handleIdleCameraActivation

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__onForceDisable

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.initialize

- Kind: method
- Signature: (self, distanceDelta, angelsDelta, smoothing)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "distanceDelta", 
      "angelsDelta", 
      "smoothing"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.onWindowAccessibilityChanged

- Kind: method
- Signature: (self, isAccessible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAccessible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.setEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore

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

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore", 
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

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore", 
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

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore", 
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

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore", 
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

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore", 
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

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore", 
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

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore", 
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

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore", 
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

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore", 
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

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore", 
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

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore", 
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

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore", 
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

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore", 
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

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore", 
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

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore", 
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

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore"
}

### gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.ISettingsCore", 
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

### gui.hangar_cameras.hangar_camera_parallax.TimeDeltaMeter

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

### gui.hangar_cameras.hangar_camera_parallax.TimeDeltaMeter.measureDeltaTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.TimeDeltaMeter", 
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

### gui.hangar_cameras.hangar_camera_parallax.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_cameras.hangar_camera_parallax.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_parallax.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.cubicEasing

- Kind: function
- Signature: (delta, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "delta", 
      "position"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_parallax.linearEasing

- Kind: function
- Signature: (delta, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "delta", 
      "position"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_parallax.py", 
    "first_line": 21, 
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

- gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer.destroy (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_parallax.CameraRelatedEvents — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_parallax.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_parallax.GAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__checkToSkipUpdate (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__getClampedCursor (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__handleIdleCameraActivation (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__handleKeyEvent (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__onForceDisable (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__onSettingsChanged (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax._HangarCameraParallax__update (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.activate (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.deactivate (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.destroy (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.initialize (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.isActive (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.onWindowAccessibilityChanged (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax.setEnabled (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_parallax.HangarCameraParallax — INHERITS → helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.applySetting (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.applySettings (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.clear (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.fini (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.getSetting (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.init (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.packSettings (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.isReady (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.options (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_parallax.ISettingsCore.storages (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_parallax.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_parallax.TimeDeltaMeter — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.TimeDeltaMeter.measureDeltaTime (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.TimeDeltaMeter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_parallax.Waiting — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.Waiting.cancelCallback (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.Waiting.close (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.Waiting.getWaiting (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.Waiting.getWaitingView (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.Waiting.hide (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.Waiting.isOpened (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.Waiting.isResumeLocked (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.Waiting.isSuspended (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.Waiting.isVisible (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.Waiting.resume (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.Waiting.rollback (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.Waiting.show (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.Waiting.snapshort (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_parallax.Waiting.suspend (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_parallax.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_parallax — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_parallax — IMPORTS → GUI (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_parallax — IMPORTS → Keys (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_parallax — IMPORTS → Math (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_parallax — IMPORTS → Windowing (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_parallax — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_parallax — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:39Z | runtime_introspection | Read-only REPL inventory: 69 symbols and 74 relationships.
