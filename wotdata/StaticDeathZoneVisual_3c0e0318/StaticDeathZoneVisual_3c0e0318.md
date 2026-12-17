# StaticDeathZoneVisual runtime API

- Module: StaticDeathZoneVisual
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:52Z
- Symbols: 152
- Resources: 0

## Runtime symbols

### StaticDeathZoneVisual

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BigWorld", 
    "DynamicScriptComponent", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GameEvent", 
    "GuiColorsLoader", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "StaticDeathZoneVisual", 
    "Vector3", 
    "Vector4", 
    "_BordersHelper", 
    "_BordersHelperCircle", 
    "_DrawType", 
    "absolute_import", 
    "dependency", 
    "division", 
    "enum", 
    "g_eventBus", 
    "math", 
    "settings_constants"
  ]
}

### StaticDeathZoneVisual.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### StaticDeathZoneVisual.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.DynamicScriptComponent"
}

### StaticDeathZoneVisual.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.DynamicScriptComponent"
}

### StaticDeathZoneVisual.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.DynamicScriptComponent"
}

### StaticDeathZoneVisual.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.DynamicScriptComponent"
}

### StaticDeathZoneVisual.EVENT_BUS_SCOPE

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

### StaticDeathZoneVisual.Event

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

### StaticDeathZoneVisual.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Event", 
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

### StaticDeathZoneVisual.GameEvent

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

### StaticDeathZoneVisual.IBattleSessionProvider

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

### StaticDeathZoneVisual.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

### StaticDeathZoneVisual.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

### StaticDeathZoneVisual.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

### StaticDeathZoneVisual.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

### StaticDeathZoneVisual.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

### StaticDeathZoneVisual.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

### StaticDeathZoneVisual.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider", 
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

### StaticDeathZoneVisual.ISettingsCore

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

### StaticDeathZoneVisual.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore", 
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

### StaticDeathZoneVisual.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore", 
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

### StaticDeathZoneVisual.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore", 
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

### StaticDeathZoneVisual.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore", 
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

### StaticDeathZoneVisual.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore", 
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

### StaticDeathZoneVisual.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore", 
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

### StaticDeathZoneVisual.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore", 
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

### StaticDeathZoneVisual.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore", 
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

### StaticDeathZoneVisual.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore", 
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

### StaticDeathZoneVisual.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore", 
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

### StaticDeathZoneVisual.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

### StaticDeathZoneVisual.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

### StaticDeathZoneVisual.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore", 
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

### StaticDeathZoneVisual.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

### StaticDeathZoneVisual.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore", 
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

### StaticDeathZoneVisual.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore", 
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

### StaticDeathZoneVisual.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore", 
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

### StaticDeathZoneVisual.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

### StaticDeathZoneVisual.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore", 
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

### StaticDeathZoneVisual.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

### StaticDeathZoneVisual.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore", 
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

### StaticDeathZoneVisual.StaticDeathZoneVisual

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_StaticDeathZoneVisual__getCurrentColor", 
    "_StaticDeathZoneVisual__onSettingsChanged", 
    "_drawBorders", 
    "_hideBorders", 
    "_onArenaBorderTypeChanged", 
    "_onAvatarReady", 
    "_onEntityActiveChanged", 
    "_removeBorders", 
    "_spaceID", 
    "_updateBorderDrawType", 
    "getClosestPoint", 
    "getClosestPointInverted", 
    "getDimensions", 
    "getPolygon", 
    "hide", 
    "onDestroy", 
    "onHideDeathZone", 
    "onShowDeathZone", 
    "resize", 
    "sessionProvider", 
    "settingsCore", 
    "show"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### StaticDeathZoneVisual.StaticDeathZoneVisual._StaticDeathZoneVisual__getCurrentColor

- Kind: method
- Signature: (self, colorBlind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "colorBlind"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual.StaticDeathZoneVisual._StaticDeathZoneVisual__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual.StaticDeathZoneVisual._drawBorders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual.StaticDeathZoneVisual._hideBorders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual.StaticDeathZoneVisual._onArenaBorderTypeChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual.StaticDeathZoneVisual._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual.StaticDeathZoneVisual._onEntityActiveChanged

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual.StaticDeathZoneVisual._removeBorders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual.StaticDeathZoneVisual._spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual"
}

### StaticDeathZoneVisual.StaticDeathZoneVisual._updateBorderDrawType

- Kind: method
- Signature: (self, arenaDrawType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDrawType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual.StaticDeathZoneVisual.getClosestPoint

- Kind: method
- Signature: (self, point, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "point", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual.StaticDeathZoneVisual.getClosestPointInverted

- Kind: method
- Signature: (self, point, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "point", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual.StaticDeathZoneVisual.getDimensions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual.StaticDeathZoneVisual.getPolygon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual.StaticDeathZoneVisual.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual.StaticDeathZoneVisual.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual.StaticDeathZoneVisual.resize

- Kind: method
- Signature: (self, position, size, rotation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "size", 
      "rotation"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual.StaticDeathZoneVisual.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### StaticDeathZoneVisual.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

### StaticDeathZoneVisual.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

### StaticDeathZoneVisual.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

### StaticDeathZoneVisual.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

### StaticDeathZoneVisual.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

### StaticDeathZoneVisual.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

### StaticDeathZoneVisual.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

### StaticDeathZoneVisual.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

### StaticDeathZoneVisual.Vector4

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "tuple", 
    "w", 
    "x", 
    "y", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### StaticDeathZoneVisual.Vector4.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector4, arg0: Vector4) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector4.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector4.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector4.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector4, arg0: Vector4) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector4.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector4.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector4.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector4) -> Vector4


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector4) -> Vector4\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector4.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector4) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector4) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector4.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

### StaticDeathZoneVisual.Vector4.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

### StaticDeathZoneVisual.Vector4.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

### StaticDeathZoneVisual.Vector4.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector4) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector4) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector4.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector4) -> None


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector4) -> None\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector4.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector4, arg0: float) -> Vector4

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector4, arg0: float) -> Vector4\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector4.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector4, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector4, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector4.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector4.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector4, arg0: Vector4) -> bool


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector4, arg0: Vector4) -> bool\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector4.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector4) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector4) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### StaticDeathZoneVisual.Vector4.w

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

### StaticDeathZoneVisual.Vector4.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

### StaticDeathZoneVisual.Vector4.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

### StaticDeathZoneVisual.Vector4.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

### StaticDeathZoneVisual._BordersHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "bounds", 
    "getClosestPoint", 
    "getClosestPointInverted", 
    "init", 
    "polygon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### StaticDeathZoneVisual._BordersHelper.bounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual._BordersHelper"
}

### StaticDeathZoneVisual._BordersHelper.getClosestPoint

- Kind: method
- Signature: (self, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual._BordersHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "point"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual._BordersHelper.getClosestPointInverted

- Kind: method
- Signature: (self, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual._BordersHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "point"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual._BordersHelper.init

- Kind: method
- Signature: (self, center, size, rotation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual._BordersHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "center", 
      "size", 
      "rotation"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual._BordersHelper.polygon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual._BordersHelper"
}

### StaticDeathZoneVisual._BordersHelperCircle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EPSILON", 
    "getClosestPoint", 
    "getClosestPointInverted", 
    "init"
  ], 
  "bases": [
    "StaticDeathZoneVisual._BordersHelper"
  ]
}

### StaticDeathZoneVisual._BordersHelperCircle.getClosestPoint

- Kind: method
- Signature: (self, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual._BordersHelperCircle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "point"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual._BordersHelperCircle.getClosestPointInverted

- Kind: method
- Signature: (self, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual._BordersHelperCircle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "point"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual._BordersHelperCircle.init

- Kind: method
- Signature: (self, center, size, rotation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZoneVisual._BordersHelperCircle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "center", 
      "size", 
      "rotation"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZoneVisual._DrawType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "NORMAL", 
    "STRIPES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- StaticDeathZoneVisual.DynamicScriptComponent — DECLARES_METHOD → StaticDeathZoneVisual.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- StaticDeathZoneVisual.DynamicScriptComponent — DECLARES_METHOD → StaticDeathZoneVisual.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- StaticDeathZoneVisual.DynamicScriptComponent — DECLARES_METHOD → StaticDeathZoneVisual.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- StaticDeathZoneVisual.DynamicScriptComponent — DECLARES_METHOD → StaticDeathZoneVisual.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- StaticDeathZoneVisual.DynamicScriptComponent — DECLARES_PROPERTY → StaticDeathZoneVisual.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- StaticDeathZoneVisual.DynamicScriptComponent — DECLARES_PROPERTY → StaticDeathZoneVisual.DynamicScriptComponent._isValid (Runtime property descriptor)
- StaticDeathZoneVisual.DynamicScriptComponent — DECLARES_PROPERTY → StaticDeathZoneVisual.DynamicScriptComponent.keyName (Runtime property descriptor)
- StaticDeathZoneVisual.DynamicScriptComponent — DECLARES_PROPERTY → StaticDeathZoneVisual.DynamicScriptComponent.spaceID (Runtime property descriptor)
- StaticDeathZoneVisual.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- StaticDeathZoneVisual.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- StaticDeathZoneVisual.Event — DECLARES_METHOD → StaticDeathZoneVisual.Event.clear (Runtime class dictionary)
- StaticDeathZoneVisual.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- StaticDeathZoneVisual.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.exit (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.getCtx (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.start (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.stop (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZoneVisual.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_PROPERTY → StaticDeathZoneVisual.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_PROPERTY → StaticDeathZoneVisual.IBattleSessionProvider.battleCache (Runtime property descriptor)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_PROPERTY → StaticDeathZoneVisual.IBattleSessionProvider.dynamic (Runtime property descriptor)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_PROPERTY → StaticDeathZoneVisual.IBattleSessionProvider.invitations (Runtime property descriptor)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_PROPERTY → StaticDeathZoneVisual.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- StaticDeathZoneVisual.IBattleSessionProvider — DECLARES_PROPERTY → StaticDeathZoneVisual.IBattleSessionProvider.shared (Runtime property descriptor)
- StaticDeathZoneVisual.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- StaticDeathZoneVisual.ISettingsCore — DECLARES_METHOD → StaticDeathZoneVisual.ISettingsCore.applySetting (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore — DECLARES_METHOD → StaticDeathZoneVisual.ISettingsCore.applySettings (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore — DECLARES_METHOD → StaticDeathZoneVisual.ISettingsCore.applyStorages (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore — DECLARES_METHOD → StaticDeathZoneVisual.ISettingsCore.clear (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore — DECLARES_METHOD → StaticDeathZoneVisual.ISettingsCore.clearStorages (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore — DECLARES_METHOD → StaticDeathZoneVisual.ISettingsCore.confirmChanges (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore — DECLARES_METHOD → StaticDeathZoneVisual.ISettingsCore.fini (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore — DECLARES_METHOD → StaticDeathZoneVisual.ISettingsCore.getApplyMethod (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore — DECLARES_METHOD → StaticDeathZoneVisual.ISettingsCore.getSetting (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore — DECLARES_METHOD → StaticDeathZoneVisual.ISettingsCore.init (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore — DECLARES_METHOD → StaticDeathZoneVisual.ISettingsCore.isSettingChanged (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore — DECLARES_METHOD → StaticDeathZoneVisual.ISettingsCore.packSettings (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore — DECLARES_METHOD → StaticDeathZoneVisual.ISettingsCore.previewSetting (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore — DECLARES_METHOD → StaticDeathZoneVisual.ISettingsCore.revertSettings (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore — DECLARES_METHOD → StaticDeathZoneVisual.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore — DECLARES_METHOD → StaticDeathZoneVisual.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore — DECLARES_PROPERTY → StaticDeathZoneVisual.ISettingsCore.interfaceScale (Runtime property descriptor)
- StaticDeathZoneVisual.ISettingsCore — DECLARES_PROPERTY → StaticDeathZoneVisual.ISettingsCore.isReady (Runtime property descriptor)
- StaticDeathZoneVisual.ISettingsCore — DECLARES_PROPERTY → StaticDeathZoneVisual.ISettingsCore.options (Runtime property descriptor)
- StaticDeathZoneVisual.ISettingsCore — DECLARES_PROPERTY → StaticDeathZoneVisual.ISettingsCore.serverSettings (Runtime property descriptor)
- StaticDeathZoneVisual.ISettingsCore — DECLARES_PROPERTY → StaticDeathZoneVisual.ISettingsCore.storages (Runtime property descriptor)
- StaticDeathZoneVisual.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- StaticDeathZoneVisual.StaticDeathZoneVisual — DECLARES_METHOD → StaticDeathZoneVisual.StaticDeathZoneVisual._StaticDeathZoneVisual__getCurrentColor (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual — DECLARES_METHOD → StaticDeathZoneVisual.StaticDeathZoneVisual._StaticDeathZoneVisual__onSettingsChanged (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual — DECLARES_METHOD → StaticDeathZoneVisual.StaticDeathZoneVisual._drawBorders (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual — DECLARES_METHOD → StaticDeathZoneVisual.StaticDeathZoneVisual._hideBorders (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual — DECLARES_METHOD → StaticDeathZoneVisual.StaticDeathZoneVisual._onArenaBorderTypeChanged (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual — DECLARES_METHOD → StaticDeathZoneVisual.StaticDeathZoneVisual._onAvatarReady (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual — DECLARES_METHOD → StaticDeathZoneVisual.StaticDeathZoneVisual._onEntityActiveChanged (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual — DECLARES_METHOD → StaticDeathZoneVisual.StaticDeathZoneVisual._removeBorders (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual — DECLARES_METHOD → StaticDeathZoneVisual.StaticDeathZoneVisual._updateBorderDrawType (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual — DECLARES_METHOD → StaticDeathZoneVisual.StaticDeathZoneVisual.getClosestPoint (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual — DECLARES_METHOD → StaticDeathZoneVisual.StaticDeathZoneVisual.getClosestPointInverted (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual — DECLARES_METHOD → StaticDeathZoneVisual.StaticDeathZoneVisual.getDimensions (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual — DECLARES_METHOD → StaticDeathZoneVisual.StaticDeathZoneVisual.getPolygon (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual — DECLARES_METHOD → StaticDeathZoneVisual.StaticDeathZoneVisual.hide (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual — DECLARES_METHOD → StaticDeathZoneVisual.StaticDeathZoneVisual.onDestroy (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual — DECLARES_METHOD → StaticDeathZoneVisual.StaticDeathZoneVisual.resize (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual — DECLARES_METHOD → StaticDeathZoneVisual.StaticDeathZoneVisual.show (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual — DECLARES_PROPERTY → StaticDeathZoneVisual.StaticDeathZoneVisual._spaceID (Runtime property descriptor)
- StaticDeathZoneVisual.StaticDeathZoneVisual — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- StaticDeathZoneVisual.Vector3 — DECLARES_METHOD → StaticDeathZoneVisual.Vector3.angle (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 — DECLARES_METHOD → StaticDeathZoneVisual.Vector3.cross2D (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 — DECLARES_METHOD → StaticDeathZoneVisual.Vector3.distSqrTo (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 — DECLARES_METHOD → StaticDeathZoneVisual.Vector3.distTo (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 — DECLARES_METHOD → StaticDeathZoneVisual.Vector3.dot (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 — DECLARES_METHOD → StaticDeathZoneVisual.Vector3.flatDistSqrTo (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 — DECLARES_METHOD → StaticDeathZoneVisual.Vector3.flatDistTo (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 — DECLARES_METHOD → StaticDeathZoneVisual.Vector3.getVector (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 — DECLARES_METHOD → StaticDeathZoneVisual.Vector3.isFinite (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 — DECLARES_METHOD → StaticDeathZoneVisual.Vector3.isZero (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 — DECLARES_METHOD → StaticDeathZoneVisual.Vector3.list (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 — DECLARES_METHOD → StaticDeathZoneVisual.Vector3.normalise (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 — DECLARES_METHOD → StaticDeathZoneVisual.Vector3.scale (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 — DECLARES_METHOD → StaticDeathZoneVisual.Vector3.set (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 — DECLARES_METHOD → StaticDeathZoneVisual.Vector3.setPitchYaw (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 — DECLARES_METHOD → StaticDeathZoneVisual.Vector3.setVector (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 — DECLARES_METHOD → StaticDeathZoneVisual.Vector3.signedAngle (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 — DECLARES_METHOD → StaticDeathZoneVisual.Vector3.tuple (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 — DECLARES_PROPERTY → StaticDeathZoneVisual.Vector3.isReference (Runtime property descriptor)
- StaticDeathZoneVisual.Vector3 — DECLARES_PROPERTY → StaticDeathZoneVisual.Vector3.length (Runtime property descriptor)
- StaticDeathZoneVisual.Vector3 — DECLARES_PROPERTY → StaticDeathZoneVisual.Vector3.lengthSquared (Runtime property descriptor)
- StaticDeathZoneVisual.Vector3 — DECLARES_PROPERTY → StaticDeathZoneVisual.Vector3.pitch (Runtime property descriptor)
- StaticDeathZoneVisual.Vector3 — DECLARES_PROPERTY → StaticDeathZoneVisual.Vector3.x (Runtime property descriptor)
- StaticDeathZoneVisual.Vector3 — DECLARES_PROPERTY → StaticDeathZoneVisual.Vector3.y (Runtime property descriptor)
- StaticDeathZoneVisual.Vector3 — DECLARES_PROPERTY → StaticDeathZoneVisual.Vector3.yaw (Runtime property descriptor)
- StaticDeathZoneVisual.Vector3 — DECLARES_PROPERTY → StaticDeathZoneVisual.Vector3.z (Runtime property descriptor)
- StaticDeathZoneVisual.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- StaticDeathZoneVisual.Vector4 — DECLARES_METHOD → StaticDeathZoneVisual.Vector4.cross2D (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 — DECLARES_METHOD → StaticDeathZoneVisual.Vector4.distSqrTo (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 — DECLARES_METHOD → StaticDeathZoneVisual.Vector4.distTo (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 — DECLARES_METHOD → StaticDeathZoneVisual.Vector4.dot (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 — DECLARES_METHOD → StaticDeathZoneVisual.Vector4.flatDistSqrTo (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 — DECLARES_METHOD → StaticDeathZoneVisual.Vector4.flatDistTo (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 — DECLARES_METHOD → StaticDeathZoneVisual.Vector4.getVector (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 — DECLARES_METHOD → StaticDeathZoneVisual.Vector4.isFinite (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 — DECLARES_METHOD → StaticDeathZoneVisual.Vector4.list (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 — DECLARES_METHOD → StaticDeathZoneVisual.Vector4.normalise (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 — DECLARES_METHOD → StaticDeathZoneVisual.Vector4.scale (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 — DECLARES_METHOD → StaticDeathZoneVisual.Vector4.set (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 — DECLARES_METHOD → StaticDeathZoneVisual.Vector4.setPitchYaw (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 — DECLARES_METHOD → StaticDeathZoneVisual.Vector4.setVector (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 — DECLARES_METHOD → StaticDeathZoneVisual.Vector4.tuple (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 — DECLARES_PROPERTY → StaticDeathZoneVisual.Vector4.isReference (Runtime property descriptor)
- StaticDeathZoneVisual.Vector4 — DECLARES_PROPERTY → StaticDeathZoneVisual.Vector4.length (Runtime property descriptor)
- StaticDeathZoneVisual.Vector4 — DECLARES_PROPERTY → StaticDeathZoneVisual.Vector4.lengthSquared (Runtime property descriptor)
- StaticDeathZoneVisual.Vector4 — DECLARES_PROPERTY → StaticDeathZoneVisual.Vector4.w (Runtime property descriptor)
- StaticDeathZoneVisual.Vector4 — DECLARES_PROPERTY → StaticDeathZoneVisual.Vector4.x (Runtime property descriptor)
- StaticDeathZoneVisual.Vector4 — DECLARES_PROPERTY → StaticDeathZoneVisual.Vector4.y (Runtime property descriptor)
- StaticDeathZoneVisual.Vector4 — DECLARES_PROPERTY → StaticDeathZoneVisual.Vector4.z (Runtime property descriptor)
- StaticDeathZoneVisual.Vector4 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- StaticDeathZoneVisual._BordersHelperCircle — DECLARES_METHOD → StaticDeathZoneVisual._BordersHelperCircle.getClosestPoint (Runtime class dictionary)
- StaticDeathZoneVisual._BordersHelperCircle — DECLARES_METHOD → StaticDeathZoneVisual._BordersHelperCircle.getClosestPointInverted (Runtime class dictionary)
- StaticDeathZoneVisual._BordersHelperCircle — DECLARES_METHOD → StaticDeathZoneVisual._BordersHelperCircle.init (Runtime class dictionary)
- StaticDeathZoneVisual._BordersHelperCircle — INHERITS → StaticDeathZoneVisual._BordersHelper (Runtime class __bases__)
- StaticDeathZoneVisual._BordersHelper — DECLARES_METHOD → StaticDeathZoneVisual._BordersHelper.getClosestPoint (Runtime class dictionary)
- StaticDeathZoneVisual._BordersHelper — DECLARES_METHOD → StaticDeathZoneVisual._BordersHelper.getClosestPointInverted (Runtime class dictionary)
- StaticDeathZoneVisual._BordersHelper — DECLARES_METHOD → StaticDeathZoneVisual._BordersHelper.init (Runtime class dictionary)
- StaticDeathZoneVisual._BordersHelper — DECLARES_PROPERTY → StaticDeathZoneVisual._BordersHelper.bounds (Runtime property descriptor)
- StaticDeathZoneVisual._BordersHelper — DECLARES_PROPERTY → StaticDeathZoneVisual._BordersHelper.polygon (Runtime property descriptor)
- StaticDeathZoneVisual._BordersHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- StaticDeathZoneVisual._DrawType — INHERITS → enum.IntEnum (Runtime class __bases__)
- StaticDeathZoneVisual — IMPORTS → BigWorld (Runtime module namespace reference)
- StaticDeathZoneVisual — IMPORTS → account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- StaticDeathZoneVisual — IMPORTS → enum (Runtime module namespace reference)
- StaticDeathZoneVisual — IMPORTS → gui.doc_loaders.GuiColorsLoader (Runtime module namespace reference)
- StaticDeathZoneVisual — IMPORTS → helpers.dependency (Runtime module namespace reference)
- StaticDeathZoneVisual — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:52Z | runtime_introspection | Read-only REPL inventory: 152 symbols and 157 relationships.
