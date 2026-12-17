# gui.battle_control.controllers.w2gt.w2gt_plugin runtime API

- Module: gui.battle_control.controllers.w2gt.w2gt_plugin
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:48Z
- Symbols: 145
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.w2gt.w2gt_plugin

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "Event", 
    "EventManager", 
    "GAME", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "MarkerType", 
    "Math", 
    "STAGE", 
    "SimpleNotifier", 
    "W2GTPlugin", 
    "W2GT_STAGES", 
    "_ARENA_PERIOD_TO_STAGE", 
    "_CALL_INTERVAL", 
    "_PermanentPlugin", 
    "_STAGE_MAP", 
    "_SUB_PLUGINS", 
    "_StageData", 
    "_SubPlugin", 
    "_SubPluginArrival", 
    "_SubPluginOngoing", 
    "_W2GT_BATTLE_ZONE_TYPE", 
    "absolute_import", 
    "avatar_getter", 
    "defaultdict", 
    "dependency", 
    "enum", 
    "isPointInsidePolygonByRayTracing", 
    "namedtuple", 
    "typing"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager"
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.GAME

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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider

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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider"
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore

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

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore"
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.MarkerType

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

### gui.battle_control.controllers.w2gt.w2gt_plugin.MarkerType.getEnumValueByName

- Kind: method
- Signature: (markerTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.MarkerType", 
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

### gui.battle_control.controllers.w2gt.w2gt_plugin.STAGE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ARRIVAL", 
    "FINISHED", 
    "ONGOING", 
    "WAITING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "hasValue"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.STAGE.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.STAGE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.SimpleNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_W2GTPlugin__addSubPlugin", 
    "_W2GTPlugin__changeSubPlugin", 
    "_W2GTPlugin__destroyWaitedSubPlugins", 
    "_W2GTPlugin__getInitialStage", 
    "_W2GTPlugin__notify", 
    "_W2GTPlugin__onSubPluginStageChanged", 
    "_W2GTPlugin__removeSubPlugin", 
    "_W2GTPlugin__setupStage", 
    "_W2GTPlugin__updateStage", 
    "_W2GTPlugin__updateSubPlugin", 
    "clear", 
    "initialize", 
    "setDestroyed", 
    "updatePeriod"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__addSubPlugin

- Kind: method
- Signature: (self, subPluginCls, period, stageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "subPluginCls", 
      "period", 
      "stageData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__changeSubPlugin

- Kind: method
- Signature: (self, period, stageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "period", 
      "stageData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__destroyWaitedSubPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__getInitialStage

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__notify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__onSubPluginStageChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "stage", 
      "ctx", 
      "startTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__removeSubPlugin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__setupStage

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__updateStage

- Kind: method
- Signature: (self, stageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stageData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__updateSubPlugin

- Kind: method
- Signature: (self, period, stageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "period", 
      "stageData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin.initialize

- Kind: method
- Signature: (self, dataMgr, period, periodStartTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dataMgr", 
      "period", 
      "periodStartTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin.setDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin.updatePeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.W2GT_STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "STAGE1", 
    "STAGE2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._CALL_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_PermanentPlugin__finishGui", 
    "_PermanentPlugin__getComponent", 
    "_PermanentPlugin__initializeGui", 
    "_PermanentPlugin__onEnableChanged", 
    "_PermanentPlugin__onRandomEventStarted", 
    "_PermanentPlugin__onSettingsChanged", 
    "_PermanentPlugin__sessionProvider", 
    "_PermanentPlugin__settingsCore", 
    "_PermanentPlugin__updateZones", 
    "_isEnabled", 
    "clear", 
    "initialize", 
    "updateStage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__finishGui

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__getComponent

- Kind: method
- Signature: (self, zoneMarkerID, bcMarkerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "zoneMarkerID", 
      "bcMarkerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__initializeGui

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__onEnableChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__onRandomEventStarted

- Kind: method
- Signature: (self, zoneMarker, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "zoneMarker", 
      "matrix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__updateZones

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin"
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin.initialize

- Kind: method
- Signature: (self, dataMgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataMgr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin.updateStage

- Kind: method
- Signature: (self, stage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._StageData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getCtx", 
    "getNextStageStartTime", 
    "passedTime"
  ], 
  "bases": [
    "gui.battle_control.controllers.w2gt.w2gt_plugin._StageData"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._StageData.getCtx

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._StageData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._StageData.getNextStageStartTime

- Kind: method
- Signature: (self, stageTimeLimit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._StageData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stageTimeLimit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._StageData.passedTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._StageData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_NEXT_STAGE", 
    "_STAGE", 
    "_SubPlugin__activate", 
    "_SubPlugin__clearDurationCallback", 
    "_SubPlugin__inactivate", 
    "_SubPlugin__onSettingsChanged", 
    "_SubPlugin__runStageCooldown", 
    "_SubPlugin__settingsCore", 
    "_buildExitContext", 
    "_finishStage", 
    "_getActionTime", 
    "_getNextStage", 
    "_isEnabled", 
    "_onActivate", 
    "_onEnableChanged", 
    "_ownPosition", 
    "_ownVehicle", 
    "_preInitialize", 
    "_update", 
    "beforeDestroy", 
    "canDestroy", 
    "config", 
    "dataMgr", 
    "destroy", 
    "initialize", 
    "isActive", 
    "isReadyToDestroy", 
    "stage", 
    "update", 
    "updateStage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._SubPlugin__activate

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._SubPlugin__clearDurationCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._SubPlugin__inactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._SubPlugin__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._SubPlugin__runStageCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._buildExitContext

- Kind: method
- Signature: (self, nextStage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nextStage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._finishStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._getActionTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._getNextStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._onActivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._onEnableChanged

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._ownPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._ownVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._preInitialize

- Kind: method
- Signature: (self, dataMgr, stageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataMgr", 
      "stageData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.beforeDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.canDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.dataMgr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.initialize

- Kind: method
- Signature: (self, period, dataMgr, stageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "period", 
      "dataMgr", 
      "stageData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.isReadyToDestroy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.stage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.updateStage

- Kind: method
- Signature: (self, period, stage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "period", 
      "stage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginArrival

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_NEXT_STAGE", 
    "_STAGE", 
    "_buildExitContext", 
    "_preInitialize"
  ], 
  "bases": [
    "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginArrival._buildExitContext

- Kind: method
- Signature: (self, nextStage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginArrival", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nextStage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginArrival._preInitialize

- Kind: method
- Signature: (self, dataMgr, stageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginArrival", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataMgr", 
      "stageData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_NEXT_STAGE", 
    "_STAGE", 
    "_buildExitContext", 
    "_finishStage", 
    "_update"
  ], 
  "bases": [
    "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing._buildExitContext

- Kind: method
- Signature: (self, nextStage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nextStage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing._finishStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_plugin.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin._W2GT_BATTLE_ZONE_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.defaultdict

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

### gui.battle_control.controllers.w2gt.w2gt_plugin.isPointInsidePolygonByRayTracing

- Kind: function
- Signature: (point, polygon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "point", 
      "polygon"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_helper.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_plugin.namedtuple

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

- gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager.clear (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager.register (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager.hasAnyListener (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin.Event — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.Event.clear (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin.GAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.applySetting (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.applySettings (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.clear (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.fini (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.getSetting (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.init (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.packSettings (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.isReady (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.options (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore.storages (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin.MarkerType — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.MarkerType.getEnumValueByName (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.MarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin.STAGE — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.STAGE.hasValue (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.STAGE — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin.SimpleNotifier — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__addSubPlugin (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__changeSubPlugin (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__destroyWaitedSubPlugins (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__getInitialStage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__notify (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__onSubPluginStageChanged (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__removeSubPlugin (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__setupStage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__updateStage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin._W2GTPlugin__updateSubPlugin (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin.clear (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin.initialize (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin.setDestroyed (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin.updatePeriod (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GTPlugin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin.W2GT_STAGES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__finishGui (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__getComponent (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__initializeGui (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__onEnableChanged (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__onRandomEventStarted (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__onSettingsChanged (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._PermanentPlugin__updateZones (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin.clear (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin.initialize (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin.updateStage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin._isEnabled (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin._PermanentPlugin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin._StageData — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._StageData.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._StageData — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._StageData.getNextStageStartTime (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._StageData — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._StageData.passedTime (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._StageData — INHERITS → gui.battle_control.controllers.w2gt.w2gt_plugin._StageData (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginArrival — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginArrival._buildExitContext (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginArrival — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginArrival._preInitialize (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginArrival — INHERITS → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing._buildExitContext (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing._finishStage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing._update (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPluginOngoing — INHERITS → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._SubPlugin__activate (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._SubPlugin__clearDurationCallback (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._SubPlugin__inactivate (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._SubPlugin__onSettingsChanged (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._SubPlugin__runStageCooldown (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._buildExitContext (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._finishStage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._getActionTime (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._getNextStage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._onActivate (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._onEnableChanged (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._preInitialize (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._update (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.beforeDestroy (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.canDestroy (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.destroy (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.initialize (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.update (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.updateStage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._isEnabled (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._ownPosition (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin._ownVehicle (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.config (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.dataMgr (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.isActive (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.isReadyToDestroy (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin.stage (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_plugin._SubPlugin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_plugin — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_plugin — IMPORTS → Math (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_plugin — IMPORTS → enum (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_plugin — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_plugin — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_plugin — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:48Z | runtime_introspection | Read-only REPL inventory: 145 symbols and 145 relationships.
