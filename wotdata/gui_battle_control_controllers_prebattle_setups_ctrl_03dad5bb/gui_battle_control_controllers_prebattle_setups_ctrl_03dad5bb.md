# gui.battle_control.controllers.prebattle_setups_ctrl runtime API

- Module: gui.battle_control.controllers.prebattle_setups_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:29Z
- Symbols: 518
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.prebattle_setups_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BATTLE_CTRL_ID", 
    "BattleCooldownManager", 
    "BigWorld", 
    "CONST_CONTAINER", 
    "EXT_DATA_MODIFIERS_KEY", 
    "EXT_DATA_PROGRESSION_KEY", 
    "EXT_DATA_SLOT_KEY", 
    "GAME", 
    "IBattleSessionProvider", 
    "IGuiItemsFactory", 
    "IPrebattleSetupsController", 
    "IPrebattleSetupsListener", 
    "ISettingsCore", 
    "MethodsRules", 
    "PrebattleSetupsController", 
    "Sounds", 
    "TANK_SETUP_GROUPS", 
    "TankSetupLayouts", 
    "TankSetups", 
    "VEHICLE_SIEGE_STATE", 
    "Vehicle", 
    "VehicleState", 
    "_EXT_ENHANCEMENTS_KEY", 
    "_EXT_PROGRESSION_MODS", 
    "_EXT_RESPAWN_BOOST", 
    "_EXT_SIEGE_STATE_KEY", 
    "_SETUP_NAME_TO_LAYOUT", 
    "_SWITCH_SETUPS_ACTION", 
    "_States", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getActiveModifications", 
    "getCircularVisionRadius", 
    "getFirstReloadTime", 
    "getInstalledShells", 
    "getVehicleFactors", 
    "logging", 
    "playSound", 
    "setDisabledSwitches", 
    "setFeatures", 
    "typing", 
    "unpackActionCDs", 
    "updateInvInstalled", 
    "vehicles", 
    "viewitems"
  ]
}

### gui.battle_control.controllers.prebattle_setups_ctrl.ARENA_PERIOD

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

### gui.battle_control.controllers.prebattle_setups_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_showSysMessage", 
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

### gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager._showSysMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/battle_cooldown_manager.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/battle_cooldown_manager.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/battle_cooldown_manager.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.EXT_DATA_MODIFIERS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.EXT_DATA_PROGRESSION_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.EXT_DATA_SLOT_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.GAME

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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider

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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "playerDBID", 
      "rated7x7Seasons"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "descriptor", 
      "proxy", 
      "extraData", 
      "receivedBadges"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemTypeIdx"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeIdx", 
      "compactDecrs", 
      "proxy"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "lootBoxID", 
      "lootBoxConfig", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "itemType"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "count", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "vehicle", 
      "dismissedAt", 
      "proxy", 
      "vehicleSlotIdx", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1", 
      "", 
      "", 
      "", 
      "-1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "tmanDescr", 
      "tankmanDossierDescr", 
      "extDossier", 
      "playerDBID", 
      "currentVehicleItem"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "state", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "typeCompDescr", 
      "proxy", 
      "extData", 
      "invData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "-1", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "vehTypeCompDescr", 
      "playerDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "getCtrlScope", 
    "getPrebattleSetupsVehicle", 
    "getPrebattleVehicleID", 
    "getSlotItem", 
    "isArenaLoaded", 
    "isSelectionStarted", 
    "onCurrentShellUpdate", 
    "setCrew", 
    "setDisabledSwitches", 
    "setDynSlotType", 
    "setEnhancements", 
    "setPlayerVehicle", 
    "setPostProgression", 
    "setRespawnReloadFactor", 
    "setSetups", 
    "setSetupsIndexes", 
    "setSiegeState", 
    "setVehicleAttrs", 
    "stopSelection", 
    "switchLayout"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaPeriodController", 
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.getPrebattleSetupsVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.getPrebattleVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.getSlotItem

- Kind: method
- Signature: (self, group, layout, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "group", 
      "layout", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.isArenaLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.isSelectionStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.onCurrentShellUpdate

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setCrew

- Kind: method
- Signature: (self, vehicleID, crew)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "crew"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setDisabledSwitches

- Kind: method
- Signature: (self, vehicleID, groupIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "groupIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setDynSlotType

- Kind: method
- Signature: (self, vehicleID, dynSlotTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "dynSlotTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setEnhancements

- Kind: method
- Signature: (self, vehicleID, enhancements)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "enhancements"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setPlayerVehicle

- Kind: method
- Signature: (self, vehicleID, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setPostProgression

- Kind: method
- Signature: (self, vehicleID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "itemCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setRespawnReloadFactor

- Kind: method
- Signature: (self, vehicleID, reloadFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "reloadFactor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setSetups

- Kind: method
- Signature: (self, vehicleID, setups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "setups"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setSetupsIndexes

- Kind: method
- Signature: (self, vehicleID, setupsIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "setupsIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setSiegeState

- Kind: method
- Signature: (self, vehicleID, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "siegeState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setVehicleAttrs

- Kind: method
- Signature: (self, vehicleID, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "attrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.stopSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.switchLayout

- Kind: method
- Signature: (self, groupID, layoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupID", 
      "layoutIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "hideSetupsView", 
    "onArenaLoaded", 
    "showSetupsView", 
    "stopSetupsSelection", 
    "updateVehicleParams", 
    "updateVehicleSetups"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.hideSetupsView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.onArenaLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.showSetupsView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "isArenaLoaded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.stopSetupsSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.updateVehicleParams

- Kind: method
- Signature: (self, vehicle, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "factors"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.updateVehicleSetups

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore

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

### gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "delay", 
    "delayable", 
    "isDelayerProcessed", 
    "isSkipable", 
    "processDelayer", 
    "skip", 
    "skipListenerNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leave"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.delay

- Kind: method
- Signature: (self, delayerName, notification, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "delayerName", 
      "notification"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.isDelayerProcessed

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delayerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.isSkipable

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.processDelayer

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delayerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.skip

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.skipListenerNotification

- Kind: method
- Signature: (self, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "wrapper"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "_PrebattleSetupsController__arenaLoaded", 
    "_PrebattleSetupsController__cooldown", 
    "_PrebattleSetupsController__extData", 
    "_PrebattleSetupsController__hasValidCaps", 
    "_PrebattleSetupsController__invData", 
    "_PrebattleSetupsController__isSelectionAvailable", 
    "_PrebattleSetupsController__isSelectionShouldEnded", 
    "_PrebattleSetupsController__isSelectionShouldStarted", 
    "_PrebattleSetupsController__isSelectionStopped", 
    "_PrebattleSetupsController__itemsFactory", 
    "_PrebattleSetupsController__onFiniStepCompleted", 
    "_PrebattleSetupsController__onInitStepCompleted", 
    "_PrebattleSetupsController__onStartSelection", 
    "_PrebattleSetupsController__playerVehicleID", 
    "_PrebattleSetupsController__postProgressionState", 
    "_PrebattleSetupsController__sessionProvider", 
    "_PrebattleSetupsController__settingsCore", 
    "_PrebattleSetupsController__state", 
    "_PrebattleSetupsController__updateAmmoCtrl", 
    "_PrebattleSetupsController__updateAmmoCtrlParams", 
    "_PrebattleSetupsController__updateFeedbackParams", 
    "_PrebattleSetupsController__updateGuiVehicle", 
    "_PrebattleSetupsController__updatePeriod", 
    "_PrebattleSetupsController__updateSetupIndexes", 
    "_PrebattleSetupsController__updateSiegeState", 
    "_PrebattleSetupsController__updateState", 
    "_PrebattleSetupsController__vehicle", 
    "arenaLoadCompleted", 
    "getControllerID", 
    "getPrebattleSetupsVehicle", 
    "getPrebattleVehicleID", 
    "getSlotItem", 
    "invalidatePeriodInfo", 
    "isArenaLoaded", 
    "isSelectionEnded", 
    "isSelectionStarted", 
    "onCurrentShellUpdate", 
    "setCrew", 
    "setDisabledSwitches", 
    "setDynSlotType", 
    "setEnhancements", 
    "setInvData", 
    "setPeriodInfo", 
    "setPlayerVehicle", 
    "setPostProgression", 
    "setRespawnReloadFactor", 
    "setSetups", 
    "setSetupsIndexes", 
    "setSiegeState", 
    "setVehicleAttrs", 
    "setViewComponents", 
    "startControl", 
    "stopControl", 
    "stopSelection", 
    "switchLayout", 
    "updateLayoutIndexes"
  ], 
  "bases": [
    "gui.shared.utils.MethodsRules.MethodsRules", 
    "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
  ]
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__isSelectionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__isSelectionShouldEnded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__isSelectionShouldStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__isSelectionStopped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__onFiniStepCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__onInitStepCompleted

- Kind: method
- Signature: (self, stepState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__onStartSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__postProgressionState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateAmmoCtrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateAmmoCtrlParams

- Kind: method
- Signature: (self, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "factors"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateFeedbackParams

- Kind: method
- Signature: (self, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "factors"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateGuiVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updatePeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateSetupIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateSiegeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateState

- Kind: method
- Signature: (self, addMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "addMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.getPrebattleSetupsVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.getPrebattleVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.getSlotItem

- Kind: method
- Signature: (self, group, layout, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "group", 
      "layout", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.invalidatePeriodInfo

- Kind: method
- Signature: (self, period, endTime, length, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "period", 
      "endTime", 
      "length", 
      "additionalInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.isArenaLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.isSelectionEnded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.isSelectionStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.onCurrentShellUpdate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setCrew

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setDisabledSwitches

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setDynSlotType

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setEnhancements

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setInvData

- Kind: method
- Signature: (self, setups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setups"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setPeriodInfo

- Kind: method
- Signature: (self, period, endTime, length, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "period", 
      "endTime", 
      "length", 
      "additionalInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setPlayerVehicle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setPostProgression

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setRespawnReloadFactor

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setSetups

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setSetupsIndexes

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setSiegeState

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setVehicleAttrs

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.stopSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.switchLayout

- Kind: method
- Signature: (self, groupID, layoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupID", 
      "layoutIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.updateLayoutIndexes

- Kind: method
- Signature: (self, setupsIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupsIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Sounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "COMMON_SOUND_SPACE", 
    "ENTER", 
    "ENTER_ELITE_VIEW", 
    "GAMEPLAY_SETUP_SWITCH", 
    "MODIFICATION_DESTROY", 
    "MODIFICATION_MOUNT", 
    "SETUP_SWITCH", 
    "STATE_PLACE", 
    "STATE_PLACE_PP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.controllers.prebattle_setups_ctrl.TankSetupLayouts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE_BOOSTERS", 
    "EQUIPMENT", 
    "OPTIONAL_DEVICES", 
    "SHELLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_setups_ctrl.TankSetups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE_BOOSTERS", 
    "EQUIPMENT", 
    "OPTIONAL_DEVICES", 
    "SHELLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE.getMode

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE.isEnabled

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE.toString

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_VehicleState__getDefaultDisabledSwitchesState", 
    "_VehicleState__getDefaultFeaturesState", 
    "_VehicleState__getDefaultPairsState", 
    "_VehicleState__getDefaultUnlocksState", 
    "_disabledSwitches", 
    "_features", 
    "_pairs", 
    "_unlocks", 
    "addDisabledSwitch", 
    "addFeature", 
    "addUnlock", 
    "clean", 
    "disabledSwitches", 
    "features", 
    "getDefaultState", 
    "getPair", 
    "hasFeature", 
    "isEmpty", 
    "isResearchedTree", 
    "isSwitchDisabled", 
    "isUnlocked", 
    "pairs", 
    "removeDisabledSwitch", 
    "removeFeature", 
    "removePair", 
    "removeUnlock", 
    "setPair", 
    "toActionCDs", 
    "toBattleActionCDsPack", 
    "toRawData", 
    "toggleSwitchLayout", 
    "unlocks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState._VehicleState__getDefaultDisabledSwitchesState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState._VehicleState__getDefaultFeaturesState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState._VehicleState__getDefaultPairsState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState._VehicleState__getDefaultUnlocksState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.addDisabledSwitch

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.addFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.addUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.clean

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "removeUnlocks", 
      "removePairs", 
      "removeFeatures", 
      "removeDisabledSwitches"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.disabledSwitches

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.features

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.getDefaultState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.getPair

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.hasFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.isResearchedTree

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.isSwitchDisabled

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.isUnlocked

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.pairs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.removeDisabledSwitch

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.removeFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.removePair

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.removeUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.setPair

- Kind: method
- Signature: (self, stepID, pairTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stepID", 
      "pairTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.toActionCDs

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.toBattleActionCDsPack

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.toRawData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.toggleSwitchLayout

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.unlocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState"
}

### gui.battle_control.controllers.prebattle_setups_ctrl._EXT_ENHANCEMENTS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.prebattle_setups_ctrl._EXT_PROGRESSION_MODS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.prebattle_setups_ctrl._EXT_RESPAWN_BOOST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.prebattle_setups_ctrl._EXT_SIEGE_STATE_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.prebattle_setups_ctrl._SWITCH_SETUPS_ACTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.prebattle_setups_ctrl._States

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CREW", 
    "DISABLED_SWITCHES", 
    "DYN_SLOT", 
    "ENHANCEMENTS", 
    "IDLE", 
    "INIT_COMPLETE", 
    "INIT_READY", 
    "PROGRESSION", 
    "RESPAWN", 
    "SELECTION_AWAIT_HIDING", 
    "SELECTION_ENDED", 
    "SELECTION_STARTED", 
    "SELECTION_STOPPED", 
    "SETUPS", 
    "SETUPS_INDEXES", 
    "VEHICLE_ID"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.controllers.prebattle_setups_ctrl._logger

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

### gui.battle_control.controllers.prebattle_setups_ctrl.getActiveModifications

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "actionCDs", 
      "vppCache", 
      "postProgressionTree"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.getCircularVisionRadius

- Kind: function
- Signature: (vehicleDescr, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescr", 
      "factors"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.getFirstReloadTime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehicleDescr", 
      "factors", 
      "ignoreRespawn", 
      "shellsAmount"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "0"
    ], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.getInstalledShells

- Kind: function
- Signature: (shellsCDs, shellsLayout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "shellsCDs", 
      "shellsLayout"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/helpers.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.getVehicleFactors

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle", 
      "situationalBonuses", 
      "isModifySkillProcessors"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/functions.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.playSound

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/sounds.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.setDisabledSwitches

- Kind: function
- Signature: (state, groupIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "state", 
      "groupIDs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/helpers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.setFeatures

- Kind: function
- Signature: (state, actionCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "state", 
      "actionCDs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/helpers.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.unpackActionCDs

- Kind: function
- Signature: (actionCDs, vppCache, treeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "actionCDs", 
      "vppCache", 
      "treeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.updateInvInstalled

- Kind: function
- Signature: (invData, setupsIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "invData", 
      "setupsIndexes"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/helpers.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_setups_ctrl.viewitems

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.prebattle_setups_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager._showSysMessage (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager.lookupName (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.BattleCooldownManager — INHERITS → gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.GAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IGuiItemsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.getPrebattleSetupsVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.getPrebattleVehicleID (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.getSlotItem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.isArenaLoaded (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.isSelectionStarted (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.onCurrentShellUpdate (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setCrew (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setDisabledSwitches (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setDynSlotType (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setEnhancements (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setPostProgression (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setRespawnReloadFactor (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setSetups (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setSetupsIndexes (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setSiegeState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.setVehicleAttrs (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.stopSelection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController.switchLayout (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaPeriodController (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsController — INHERITS → gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.hideSetupsView (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.onArenaLoaded (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.showSetupsView (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.stopSetupsSelection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.updateVehicleParams (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener.updateVehicleSetups (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.applySetting (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.applySettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.fini (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.getSetting (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.init (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.packSettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.isReady (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.options (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore.storages (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.delay (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.isDelayerProcessed (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.isSkipable (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.processDelayer (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.skip (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules.skipListenerNotification (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.MethodsRules — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__isSelectionAvailable (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__isSelectionShouldEnded (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__isSelectionShouldStarted (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__isSelectionStopped (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__onFiniStepCompleted (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__onInitStepCompleted (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__onStartSelection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateAmmoCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateAmmoCtrlParams (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateFeedbackParams (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateGuiVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updatePeriod (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateSetupIndexes (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateSiegeState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__updateState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.arenaLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.getPrebattleSetupsVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.getPrebattleVehicleID (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.getSlotItem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.invalidatePeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.isArenaLoaded (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.isSelectionEnded (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.isSelectionStarted (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.onCurrentShellUpdate (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setCrew (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setDisabledSwitches (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setDynSlotType (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setEnhancements (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setInvData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setPeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setPostProgression (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setRespawnReloadFactor (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setSetups (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setSetupsIndexes (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setSiegeState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setVehicleAttrs (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.stopSelection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.switchLayout (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController.updateLayoutIndexes (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController._PrebattleSetupsController__postProgressionState (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — INHERITS → gui.battle_control.arena_info.interfaces.IPrebattleSetupsController (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.PrebattleSetupsController — INHERITS → gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.Sounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.TankSetupLayouts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.TankSetups — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState._VehicleState__getDefaultDisabledSwitchesState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState._VehicleState__getDefaultFeaturesState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState._VehicleState__getDefaultPairsState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState._VehicleState__getDefaultUnlocksState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.addDisabledSwitch (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.addFeature (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.addUnlock (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.clean (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.getDefaultState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.getPair (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.hasFeature (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.isEmpty (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.isResearchedTree (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.isSwitchDisabled (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.isUnlocked (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.removeDisabledSwitch (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.removeFeature (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.removePair (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.removeUnlock (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.setPair (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.toActionCDs (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.toBattleActionCDsPack (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.toRawData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.toggleSwitchLayout (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.disabledSwitches (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.features (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.pairs (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState.unlocks (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.VehicleState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._buildCrew (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._compare (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._getDescriptor (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._getShortInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._mayPurchase (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._sortByType (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.clearCustomState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.copyCrew (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getAnchors (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getCustomState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getMechanics (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getOutfit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getRentPackage (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getShopIcon (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasLockMode (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasOutfit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasStyle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.initCrew (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.installPostProgression (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isGroupReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.mayPurchase (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.mayRent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.mayRestore (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.setCustomState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.setOutfits (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.battleAbilities (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.battleBoosters (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.bonuses (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.buyPrices (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.canSell (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.canTradeIn (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.canTradeOff (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.chassis (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.clanLock (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.compactDescr (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.consumables (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.crew (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.crewIndices (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.discountPercentage (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.engine (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.fuelTank (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.fullDescription (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.groupIDs (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.gun (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasConsumables (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasCrew (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasShells (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.hasTurrets (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.health (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.icon (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.iconContour (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.iconSmall (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.iconUnique (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.invID (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAlive (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isBroken (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCollectible (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCrewFull (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isDisabled (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isElite (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isEvent (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isExternalRent (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isFavorite (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isFullyElite (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isInBattle (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isInUnit (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isLocked (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isModeHidden (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isObserver (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isPremium (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isPurchased (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRentable (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRented (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isScout (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isSecret (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isSelected (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isSpecial (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isTelecom (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isUnique (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isWotPlus (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.isXPToTman (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.lastCrew (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.level (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.lock (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.longUserName (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.minRentDuration (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.minRentPrice (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.miscAttrs (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.modelState (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.modules (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.name (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.optDevices (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.outfits (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.postProgression (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.radio (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentCompensation (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentPackages (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.repairCost (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.restorePrice (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.role (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.roleActions (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.roleLabel (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.searchableUserName (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.settings (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.setupLayouts (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.shells (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.shortUserName (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.tags (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.turret (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.type (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.typeDescr (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.typeUserName (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.unlockedBy (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.userName (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle.xp (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setups_ctrl.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl._States — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setups_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.prebattle_setups_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setups_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setups_ctrl — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setups_ctrl — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setups_ctrl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:29Z | runtime_introspection | Read-only REPL inventory: 518 symbols and 504 relationships.
