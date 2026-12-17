# avatar_components.avatar_postmortem_component runtime API

- Module: avatar_components.avatar_postmortem_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:43Z
- Symbols: 145
- Resources: 0

## Runtime symbols

### avatar_components.avatar_postmortem_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AvatarPostmortemComponent", 
    "BattleReplay", 
    "CTRL_MODE_NAME", 
    "DEFAULT_POSTMORTEM_SETTINGS", 
    "GAME", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "POSTMORTEM_MODIFIERS", 
    "PostMortemControlMode", 
    "RM_STATE", 
    "SimulatedVehicleType", 
    "_TRAJECTORY_PROGRESS_DELAY", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging"
  ]
}

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_AvatarPostmortemComponent__applyPostMortemSettings", 
    "_AvatarPostmortemComponent__onSettingsSyncCompleted", 
    "_AvatarPostmortemComponent__setGameMode", 
    "_guiSessionProvider", 
    "_lobbyContext", 
    "deadOnReconnection", 
    "destroy", 
    "getNextControlMode", 
    "handleKey", 
    "isPostmortemFeatureEnabled", 
    "isPostmortemModificationActive", 
    "isSimpleDeathCam", 
    "onBecomeNonPlayer", 
    "onBecomePlayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent._AvatarPostmortemComponent__applyPostMortemSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_postmortem_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent._AvatarPostmortemComponent__onSettingsSyncCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_postmortem_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent._AvatarPostmortemComponent__setGameMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_postmortem_component.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.deadOnReconnection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent"
}

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_postmortem_component.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.getNextControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_postmortem_component.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_postmortem_component.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.isPostmortemFeatureEnabled

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "feature"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_postmortem_component.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.isPostmortemModificationActive

- Kind: method
- Signature: (self, feature, constraint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "feature", 
      "constraint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_postmortem_component.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.isSimpleDeathCam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_postmortem_component.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_postmortem_component.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_postmortem_component.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.CTRL_MODE_NAME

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

### avatar_components.avatar_postmortem_component.GAME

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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider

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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider"
}

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.IBattleSessionProvider", 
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

### avatar_components.avatar_postmortem_component.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.avatar_postmortem_component.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

### avatar_components.avatar_postmortem_component.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext"
}

### avatar_components.avatar_postmortem_component.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_postmortem_component.POSTMORTEM_MODIFIERS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "DEATHFREECAM", 
    "DISABLE_TANK_CYCLE", 
    "DISABLE_TANK_TARGET_FOLLOW", 
    "ENABLED_IF_NO_ALLY", 
    "FORCED_IF_NO_LIVES", 
    "KILLCAM", 
    "POSTMORTEM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.avatar_postmortem_component.PostMortemControlMode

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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__canSwitchVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__connectToArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__disconnectFromArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__doPreBind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__fakeSwitchToVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__finishCameraTransition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__getCameraTransitionDuration

- Kind: method
- Signature: (self, sourceVehicleID, targetVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__getInitialVehicleID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__getValidVehicleID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__getVehicleMatrix

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__handleVehicleChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__hasCameraTransitionDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__isVehicleSwitchFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__onArenaVehicleKilled

- Kind: method
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__onPeriodChange

- Kind: method
- Signature: (self, period, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__onRespawnInfoUpdated

- Kind: method
- Signature: (self, respawnInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__onVehicleLeaveWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__processRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__resetSwitchType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__setCurrentVehicleID

- Kind: method
- Signature: (self, newVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__startPostmortemDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__switch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__switchToVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__switchToViewpoint

- Kind: method
- Signature: (self, toId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__transitionToCurrentVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._destroyPostmortemDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._isPostmortemDelayEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._onMatrixBound

- Kind: method
- Signature: (self, isStatic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._onPostmortemDelayStart

- Kind: method
- Signature: (self, killerVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._onPostmortemDelayStop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode._switchToCtrlMode

- Kind: method
- Signature: (self, targetMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode.aimingMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

### avatar_components.avatar_postmortem_component.PostMortemControlMode.altTargetMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

### avatar_components.avatar_postmortem_component.PostMortemControlMode.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

### avatar_components.avatar_postmortem_component.PostMortemControlMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode.curPostmortemDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

### avatar_components.avatar_postmortem_component.PostMortemControlMode.curVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

### avatar_components.avatar_postmortem_component.PostMortemControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode.getIsPostmortemDelayEnabled

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode"
}

### avatar_components.avatar_postmortem_component.PostMortemControlMode.isSelfVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode.onSwitchViewpoint

- Kind: method
- Signature: (self, vehicleID, cameraPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode.selectPlayer

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode.selectViewPoint

- Kind: method
- Signature: (self, pointID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.PostMortemControlMode.setIsPostmortemDelayEnabled

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_postmortem_component.PostMortemControlMode", 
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

### avatar_components.avatar_postmortem_component.RM_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "NAMES", 
    "NOT_RECOVERING", 
    "PERMANENTLY_BLOCKED_FROM_RECOVERING", 
    "RECOVERING", 
    "RECOVERING_RESPAWNING", 
    "TEMPORARILY_BLOCKED_FROM_RECOVERING", 
    "TEMPORARILY_BLOCKED_RECOVER_TRY"
  ], 
  "bases": []
}

### avatar_components.avatar_postmortem_component.SimulatedVehicleType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ATTACKER", 
    "PLAYER", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.avatar_postmortem_component._TRAJECTORY_PROGRESS_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### avatar_components.avatar_postmortem_component._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent — DECLARES_METHOD → avatar_components.avatar_postmortem_component.AvatarPostmortemComponent._AvatarPostmortemComponent__applyPostMortemSettings (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent — DECLARES_METHOD → avatar_components.avatar_postmortem_component.AvatarPostmortemComponent._AvatarPostmortemComponent__onSettingsSyncCompleted (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent — DECLARES_METHOD → avatar_components.avatar_postmortem_component.AvatarPostmortemComponent._AvatarPostmortemComponent__setGameMode (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent — DECLARES_METHOD → avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.destroy (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent — DECLARES_METHOD → avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.getNextControlMode (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent — DECLARES_METHOD → avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.handleKey (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent — DECLARES_METHOD → avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.isPostmortemFeatureEnabled (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent — DECLARES_METHOD → avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.isPostmortemModificationActive (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent — DECLARES_METHOD → avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.isSimpleDeathCam (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent — DECLARES_METHOD → avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.onBecomeNonPlayer (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent — DECLARES_METHOD → avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.onBecomePlayer (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent — DECLARES_PROPERTY → avatar_components.avatar_postmortem_component.AvatarPostmortemComponent.deadOnReconnection (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.AvatarPostmortemComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_postmortem_component.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_postmortem_component.GAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.exit (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.start (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.stop (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.avatar_postmortem_component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.avatar_postmortem_component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.avatar_postmortem_component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.avatar_postmortem_component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.avatar_postmortem_component.IBattleSessionProvider.invitations (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.avatar_postmortem_component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.avatar_postmortem_component.IBattleSessionProvider.shared (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.clear (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.getBattlesCount (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.getCredentials (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.getGuiCtx (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.getPeripheryName (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.getRegionCode (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.getServerSettings (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.isAccountComplete (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.setAccountComplete (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.setCredentials (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.setServerSettings (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.update (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_METHOD → avatar_components.avatar_postmortem_component.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_PROPERTY → avatar_components.avatar_postmortem_component.ILobbyContext.collectUiStats (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.ILobbyContext — DECLARES_PROPERTY → avatar_components.avatar_postmortem_component.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_postmortem_component.POSTMORTEM_MODIFIERS — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__canSwitchVehicle (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__connectToArena (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__disconnectFromArena (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__doPreBind (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__fakeSwitchToVehicle (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__finishCameraTransition (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__getCameraTransitionDuration (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__getInitialVehicleID (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__getValidVehicleID (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__getVehicleMatrix (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__handleVehicleChange (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__hasCameraTransitionDuration (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__isVehicleSwitchFailed (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__onArenaVehicleKilled (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__onPeriodChange (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__onRespawnInfoUpdated (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__onVehicleFeedbackReceived (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__onVehicleLeaveWorld (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__processRespawn (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__resetSwitchType (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__setCurrentVehicleID (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__startPostmortemDelay (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__switch (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__switchToVehicle (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__switchToViewpoint (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._PostMortemControlMode__transitionToCurrentVehicle (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._destroyPostmortemDelay (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._isPostmortemDelayEnabled (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._onMatrixBound (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._onPostmortemDelayStart (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._onPostmortemDelayStop (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode._switchToCtrlMode (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode.create (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode.destroy (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode.disable (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode.enable (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode.getIsPostmortemDelayEnabled (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode.handleKeyEvent (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode.handleMouseEvent (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode.isSelfVehicle (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode.onRecreateDevice (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode.onSwitchViewpoint (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode.prerequisites (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode.selectPlayer (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode.selectViewPoint (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode.setGUIVisible (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_METHOD → avatar_components.avatar_postmortem_component.PostMortemControlMode.setIsPostmortemDelayEnabled (Runtime class dictionary)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_PROPERTY → avatar_components.avatar_postmortem_component.PostMortemControlMode.aimingMode (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_PROPERTY → avatar_components.avatar_postmortem_component.PostMortemControlMode.altTargetMode (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_PROPERTY → avatar_components.avatar_postmortem_component.PostMortemControlMode.camera (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_PROPERTY → avatar_components.avatar_postmortem_component.PostMortemControlMode.curPostmortemDelay (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_PROPERTY → avatar_components.avatar_postmortem_component.PostMortemControlMode.curVehicleID (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — DECLARES_PROPERTY → avatar_components.avatar_postmortem_component.PostMortemControlMode.isEnabled (Runtime property descriptor)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — INHERITS → AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- avatar_components.avatar_postmortem_component.PostMortemControlMode — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- avatar_components.avatar_postmortem_component.SimulatedVehicleType — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_postmortem_component — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- avatar_components.avatar_postmortem_component — IMPORTS → BattleReplay (Runtime module namespace reference)
- avatar_components.avatar_postmortem_component — IMPORTS → helpers.dependency (Runtime module namespace reference)
- avatar_components.avatar_postmortem_component — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:43Z | runtime_introspection | Read-only REPL inventory: 145 symbols and 146 relationships.
