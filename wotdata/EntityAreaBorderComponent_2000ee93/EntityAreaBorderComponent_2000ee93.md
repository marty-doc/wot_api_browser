# EntityAreaBorderComponent runtime API

- Module: EntityAreaBorderComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:29Z
- Symbols: 110
- Resources: 0

## Runtime symbols

### EntityAreaBorderComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "DynamicScriptComponent", 
    "EVENT_BUS_SCOPE", 
    "EntityAreaBorderComponent", 
    "GameEvent", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "Vector3", 
    "absolute_import", 
    "cached_property", 
    "dependency", 
    "division", 
    "g_eventBus", 
    "settings_constants"
  ]
}

### EntityAreaBorderComponent.DynamicScriptComponent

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

### EntityAreaBorderComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.DynamicScriptComponent", 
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

### EntityAreaBorderComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.DynamicScriptComponent"
}

### EntityAreaBorderComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.DynamicScriptComponent"
}

### EntityAreaBorderComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.DynamicScriptComponent", 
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

### EntityAreaBorderComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.DynamicScriptComponent"
}

### EntityAreaBorderComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.DynamicScriptComponent", 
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

### EntityAreaBorderComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.DynamicScriptComponent", 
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

### EntityAreaBorderComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.DynamicScriptComponent"
}

### EntityAreaBorderComponent.EVENT_BUS_SCOPE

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

### EntityAreaBorderComponent.EntityAreaBorderComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "COLOR_BLINDNESS_MATERIAL_PARAM_NAME", 
    "DRAW_TYPE_NORMAL", 
    "STRIPES_ENABLED_MATERIAL_PARAM_NAME", 
    "_onArenaBorderTypeChanged", 
    "_onAvatarReady", 
    "_onSettingsChanged", 
    "getClosestPoint", 
    "getDimensions", 
    "isBorderVisible", 
    "onDestroy", 
    "polygonCenter", 
    "sessionProvider", 
    "set_isVisible", 
    "settingsCore", 
    "updateBorderVisibility", 
    "updateColorBlindness", 
    "updateDrawStyle"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### EntityAreaBorderComponent.EntityAreaBorderComponent._onArenaBorderTypeChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.EntityAreaBorderComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/EntityAreaBorderComponent.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### EntityAreaBorderComponent.EntityAreaBorderComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.EntityAreaBorderComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/EntityAreaBorderComponent.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### EntityAreaBorderComponent.EntityAreaBorderComponent._onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.EntityAreaBorderComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/EntityAreaBorderComponent.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### EntityAreaBorderComponent.EntityAreaBorderComponent.getClosestPoint

- Kind: method
- Signature: (self, pos, searchRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.EntityAreaBorderComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pos", 
      "searchRadius"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/EntityAreaBorderComponent.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### EntityAreaBorderComponent.EntityAreaBorderComponent.getDimensions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.EntityAreaBorderComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/EntityAreaBorderComponent.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### EntityAreaBorderComponent.EntityAreaBorderComponent.isBorderVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.EntityAreaBorderComponent"
}

### EntityAreaBorderComponent.EntityAreaBorderComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.EntityAreaBorderComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/EntityAreaBorderComponent.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### EntityAreaBorderComponent.EntityAreaBorderComponent.set_isVisible

- Kind: method
- Signature: (self, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.EntityAreaBorderComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "oldValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/EntityAreaBorderComponent.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### EntityAreaBorderComponent.EntityAreaBorderComponent.updateBorderVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.EntityAreaBorderComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/EntityAreaBorderComponent.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### EntityAreaBorderComponent.EntityAreaBorderComponent.updateColorBlindness

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.EntityAreaBorderComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/EntityAreaBorderComponent.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### EntityAreaBorderComponent.EntityAreaBorderComponent.updateDrawStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.EntityAreaBorderComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/EntityAreaBorderComponent.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### EntityAreaBorderComponent.GameEvent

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

### EntityAreaBorderComponent.IBattleSessionProvider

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

### EntityAreaBorderComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

### EntityAreaBorderComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

### EntityAreaBorderComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

### EntityAreaBorderComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

### EntityAreaBorderComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

### EntityAreaBorderComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

### EntityAreaBorderComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider", 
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

### EntityAreaBorderComponent.ISettingsCore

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

### EntityAreaBorderComponent.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore", 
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

### EntityAreaBorderComponent.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore", 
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

### EntityAreaBorderComponent.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore", 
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

### EntityAreaBorderComponent.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore", 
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

### EntityAreaBorderComponent.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore", 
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

### EntityAreaBorderComponent.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore", 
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

### EntityAreaBorderComponent.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore", 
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

### EntityAreaBorderComponent.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore", 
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

### EntityAreaBorderComponent.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore", 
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

### EntityAreaBorderComponent.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore", 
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

### EntityAreaBorderComponent.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

### EntityAreaBorderComponent.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

### EntityAreaBorderComponent.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore", 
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

### EntityAreaBorderComponent.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

### EntityAreaBorderComponent.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore", 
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

### EntityAreaBorderComponent.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore", 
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

### EntityAreaBorderComponent.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore", 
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

### EntityAreaBorderComponent.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

### EntityAreaBorderComponent.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore", 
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

### EntityAreaBorderComponent.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

### EntityAreaBorderComponent.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore", 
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

### EntityAreaBorderComponent.Vector3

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

### EntityAreaBorderComponent.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### EntityAreaBorderComponent.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### EntityAreaBorderComponent.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### EntityAreaBorderComponent.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### EntityAreaBorderComponent.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### EntityAreaBorderComponent.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### EntityAreaBorderComponent.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### EntityAreaBorderComponent.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### EntityAreaBorderComponent.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### EntityAreaBorderComponent.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

### EntityAreaBorderComponent.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### EntityAreaBorderComponent.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

### EntityAreaBorderComponent.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

### EntityAreaBorderComponent.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### EntityAreaBorderComponent.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### EntityAreaBorderComponent.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

### EntityAreaBorderComponent.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### EntityAreaBorderComponent.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### EntityAreaBorderComponent.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### EntityAreaBorderComponent.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### EntityAreaBorderComponent.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### EntityAreaBorderComponent.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "EntityAreaBorderComponent.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### EntityAreaBorderComponent.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

### EntityAreaBorderComponent.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

### EntityAreaBorderComponent.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

### EntityAreaBorderComponent.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

### EntityAreaBorderComponent.cached_property

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- EntityAreaBorderComponent.DynamicScriptComponent — DECLARES_METHOD → EntityAreaBorderComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- EntityAreaBorderComponent.DynamicScriptComponent — DECLARES_METHOD → EntityAreaBorderComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- EntityAreaBorderComponent.DynamicScriptComponent — DECLARES_METHOD → EntityAreaBorderComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- EntityAreaBorderComponent.DynamicScriptComponent — DECLARES_METHOD → EntityAreaBorderComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- EntityAreaBorderComponent.DynamicScriptComponent — DECLARES_PROPERTY → EntityAreaBorderComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- EntityAreaBorderComponent.DynamicScriptComponent — DECLARES_PROPERTY → EntityAreaBorderComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- EntityAreaBorderComponent.DynamicScriptComponent — DECLARES_PROPERTY → EntityAreaBorderComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- EntityAreaBorderComponent.DynamicScriptComponent — DECLARES_PROPERTY → EntityAreaBorderComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- EntityAreaBorderComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- EntityAreaBorderComponent.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- EntityAreaBorderComponent.EntityAreaBorderComponent — DECLARES_METHOD → EntityAreaBorderComponent.EntityAreaBorderComponent._onArenaBorderTypeChanged (Runtime class dictionary)
- EntityAreaBorderComponent.EntityAreaBorderComponent — DECLARES_METHOD → EntityAreaBorderComponent.EntityAreaBorderComponent._onAvatarReady (Runtime class dictionary)
- EntityAreaBorderComponent.EntityAreaBorderComponent — DECLARES_METHOD → EntityAreaBorderComponent.EntityAreaBorderComponent._onSettingsChanged (Runtime class dictionary)
- EntityAreaBorderComponent.EntityAreaBorderComponent — DECLARES_METHOD → EntityAreaBorderComponent.EntityAreaBorderComponent.getClosestPoint (Runtime class dictionary)
- EntityAreaBorderComponent.EntityAreaBorderComponent — DECLARES_METHOD → EntityAreaBorderComponent.EntityAreaBorderComponent.getDimensions (Runtime class dictionary)
- EntityAreaBorderComponent.EntityAreaBorderComponent — DECLARES_METHOD → EntityAreaBorderComponent.EntityAreaBorderComponent.onDestroy (Runtime class dictionary)
- EntityAreaBorderComponent.EntityAreaBorderComponent — DECLARES_METHOD → EntityAreaBorderComponent.EntityAreaBorderComponent.set_isVisible (Runtime class dictionary)
- EntityAreaBorderComponent.EntityAreaBorderComponent — DECLARES_METHOD → EntityAreaBorderComponent.EntityAreaBorderComponent.updateBorderVisibility (Runtime class dictionary)
- EntityAreaBorderComponent.EntityAreaBorderComponent — DECLARES_METHOD → EntityAreaBorderComponent.EntityAreaBorderComponent.updateColorBlindness (Runtime class dictionary)
- EntityAreaBorderComponent.EntityAreaBorderComponent — DECLARES_METHOD → EntityAreaBorderComponent.EntityAreaBorderComponent.updateDrawStyle (Runtime class dictionary)
- EntityAreaBorderComponent.EntityAreaBorderComponent — DECLARES_PROPERTY → EntityAreaBorderComponent.EntityAreaBorderComponent.isBorderVisible (Runtime property descriptor)
- EntityAreaBorderComponent.EntityAreaBorderComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- EntityAreaBorderComponent.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.start (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_METHOD → EntityAreaBorderComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_PROPERTY → EntityAreaBorderComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_PROPERTY → EntityAreaBorderComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_PROPERTY → EntityAreaBorderComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_PROPERTY → EntityAreaBorderComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_PROPERTY → EntityAreaBorderComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- EntityAreaBorderComponent.IBattleSessionProvider — DECLARES_PROPERTY → EntityAreaBorderComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- EntityAreaBorderComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- EntityAreaBorderComponent.ISettingsCore — DECLARES_METHOD → EntityAreaBorderComponent.ISettingsCore.applySetting (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore — DECLARES_METHOD → EntityAreaBorderComponent.ISettingsCore.applySettings (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore — DECLARES_METHOD → EntityAreaBorderComponent.ISettingsCore.applyStorages (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore — DECLARES_METHOD → EntityAreaBorderComponent.ISettingsCore.clear (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore — DECLARES_METHOD → EntityAreaBorderComponent.ISettingsCore.clearStorages (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore — DECLARES_METHOD → EntityAreaBorderComponent.ISettingsCore.confirmChanges (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore — DECLARES_METHOD → EntityAreaBorderComponent.ISettingsCore.fini (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore — DECLARES_METHOD → EntityAreaBorderComponent.ISettingsCore.getApplyMethod (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore — DECLARES_METHOD → EntityAreaBorderComponent.ISettingsCore.getSetting (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore — DECLARES_METHOD → EntityAreaBorderComponent.ISettingsCore.init (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore — DECLARES_METHOD → EntityAreaBorderComponent.ISettingsCore.isSettingChanged (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore — DECLARES_METHOD → EntityAreaBorderComponent.ISettingsCore.packSettings (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore — DECLARES_METHOD → EntityAreaBorderComponent.ISettingsCore.previewSetting (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore — DECLARES_METHOD → EntityAreaBorderComponent.ISettingsCore.revertSettings (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore — DECLARES_METHOD → EntityAreaBorderComponent.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore — DECLARES_METHOD → EntityAreaBorderComponent.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore — DECLARES_PROPERTY → EntityAreaBorderComponent.ISettingsCore.interfaceScale (Runtime property descriptor)
- EntityAreaBorderComponent.ISettingsCore — DECLARES_PROPERTY → EntityAreaBorderComponent.ISettingsCore.isReady (Runtime property descriptor)
- EntityAreaBorderComponent.ISettingsCore — DECLARES_PROPERTY → EntityAreaBorderComponent.ISettingsCore.options (Runtime property descriptor)
- EntityAreaBorderComponent.ISettingsCore — DECLARES_PROPERTY → EntityAreaBorderComponent.ISettingsCore.serverSettings (Runtime property descriptor)
- EntityAreaBorderComponent.ISettingsCore — DECLARES_PROPERTY → EntityAreaBorderComponent.ISettingsCore.storages (Runtime property descriptor)
- EntityAreaBorderComponent.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- EntityAreaBorderComponent.Vector3 — DECLARES_METHOD → EntityAreaBorderComponent.Vector3.angle (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 — DECLARES_METHOD → EntityAreaBorderComponent.Vector3.cross2D (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 — DECLARES_METHOD → EntityAreaBorderComponent.Vector3.distSqrTo (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 — DECLARES_METHOD → EntityAreaBorderComponent.Vector3.distTo (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 — DECLARES_METHOD → EntityAreaBorderComponent.Vector3.dot (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 — DECLARES_METHOD → EntityAreaBorderComponent.Vector3.flatDistSqrTo (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 — DECLARES_METHOD → EntityAreaBorderComponent.Vector3.flatDistTo (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 — DECLARES_METHOD → EntityAreaBorderComponent.Vector3.getVector (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 — DECLARES_METHOD → EntityAreaBorderComponent.Vector3.isFinite (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 — DECLARES_METHOD → EntityAreaBorderComponent.Vector3.isZero (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 — DECLARES_METHOD → EntityAreaBorderComponent.Vector3.list (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 — DECLARES_METHOD → EntityAreaBorderComponent.Vector3.normalise (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 — DECLARES_METHOD → EntityAreaBorderComponent.Vector3.scale (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 — DECLARES_METHOD → EntityAreaBorderComponent.Vector3.set (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 — DECLARES_METHOD → EntityAreaBorderComponent.Vector3.setPitchYaw (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 — DECLARES_METHOD → EntityAreaBorderComponent.Vector3.setVector (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 — DECLARES_METHOD → EntityAreaBorderComponent.Vector3.signedAngle (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 — DECLARES_METHOD → EntityAreaBorderComponent.Vector3.tuple (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 — DECLARES_PROPERTY → EntityAreaBorderComponent.Vector3.isReference (Runtime property descriptor)
- EntityAreaBorderComponent.Vector3 — DECLARES_PROPERTY → EntityAreaBorderComponent.Vector3.length (Runtime property descriptor)
- EntityAreaBorderComponent.Vector3 — DECLARES_PROPERTY → EntityAreaBorderComponent.Vector3.lengthSquared (Runtime property descriptor)
- EntityAreaBorderComponent.Vector3 — DECLARES_PROPERTY → EntityAreaBorderComponent.Vector3.pitch (Runtime property descriptor)
- EntityAreaBorderComponent.Vector3 — DECLARES_PROPERTY → EntityAreaBorderComponent.Vector3.x (Runtime property descriptor)
- EntityAreaBorderComponent.Vector3 — DECLARES_PROPERTY → EntityAreaBorderComponent.Vector3.y (Runtime property descriptor)
- EntityAreaBorderComponent.Vector3 — DECLARES_PROPERTY → EntityAreaBorderComponent.Vector3.yaw (Runtime property descriptor)
- EntityAreaBorderComponent.Vector3 — DECLARES_PROPERTY → EntityAreaBorderComponent.Vector3.z (Runtime property descriptor)
- EntityAreaBorderComponent.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- EntityAreaBorderComponent.cached_property — INHERITS → __builtin__.object (Runtime class __bases__)
- EntityAreaBorderComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- EntityAreaBorderComponent — IMPORTS → account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- EntityAreaBorderComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:29Z | runtime_introspection | Read-only REPL inventory: 110 symbols and 112 relationships.
