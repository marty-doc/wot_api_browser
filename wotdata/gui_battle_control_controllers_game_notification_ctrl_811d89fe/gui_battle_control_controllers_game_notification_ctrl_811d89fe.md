# gui.battle_control.controllers.game_notification_ctrl runtime API

- Module: gui.battle_control.controllers.game_notification_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:18Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.game_notification_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BF_EB_MAIN_OBJECTIVES_SOUND_NOTIFICATIONS", 
    "BigWorld", 
    "CONST_CONTAINER", 
    "EPIC_BATTLE_TEAM_ID", 
    "EPIC_NOTIFICATION", 
    "EPIC_OVERTIME_SOUND_NOTIFICATIONS", 
    "EPIC_SOUND", 
    "EpicGameNotificationsController", 
    "Event", 
    "GAME_MESSAGES_CONSTS", 
    "GameNotificationsController", 
    "ID_TO_BASENAME", 
    "IViewComponentsController", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "OVERTIME_DURATION_WARNINGS", 
    "SoundGroups", 
    "TriggersManager", 
    "absolute_import", 
    "avatar_getter", 
    "defaultdict", 
    "g_playerEvents"
  ]
}

### gui.battle_control.controllers.game_notification_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.game_notification_ctrl.BF_EB_MAIN_OBJECTIVES_SOUND_NOTIFICATIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL_DOWN", 
    "ONE_DESTROYED", 
    "ONLY_ONE_LEFT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER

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

### gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER", 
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

### gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER", 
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

### gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER", 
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

### gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER", 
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

### gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER", 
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

### gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER", 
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

### gui.battle_control.controllers.game_notification_ctrl.EPIC_BATTLE_TEAM_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.game_notification_ctrl.EPIC_NOTIFICATION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BASE_ACTIVE", 
    "END_GAME", 
    "GENERAL_APPEARED", 
    "HQ_ACTIVE", 
    "HQ_BATTLE_START", 
    "HQ_DESTROYED", 
    "HQ_UNDER_ATTACK", 
    "OVERTIME", 
    "RANK_CHANGE", 
    "RETREAT", 
    "RETREAT_SUCCESSFUL", 
    "SPECIFIC_TIME", 
    "ZONE_CAPTURED", 
    "ZONE_CONTESTED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.controllers.game_notification_ctrl.EPIC_OVERTIME_SOUND_NOTIFICATIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BF_EB_OVERTIME", 
    "BF_EB_OVERTIME_START", 
    "EB_OVERTIME_COUNTDOWN", 
    "EB_OVERTIME_COUNTDOWN_STOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.game_notification_ctrl.EPIC_SOUND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "BF_EB_AIRSTRIKE_ATK", 
    "BF_EB_AIRSTRIKE_DEF", 
    "BF_EB_AIR_STRIKE_WARNING", 
    "BF_EB_AIR_SUPPORT", 
    "BF_EB_ALL_ENEMIES_DESTROYED", 
    "BF_EB_BASE_CAPTURE_SIREN_SOUND", 
    "BF_EB_CLOSED_ZONE_ARTILLERY", 
    "BF_EB_ENTER_CLOSED_ZONE", 
    "BF_EB_ENTER_PROTECTION_ZONE", 
    "BF_EB_EQUIPMENT_SOUND_LIST", 
    "BF_EB_GENERAL", 
    "BF_EB_GLOBAL_MESSAGE", 
    "BF_EB_HQ_DESTROYED_ATK_OR_DEF", 
    "BF_EB_LANDING_ZONE_PROTECTION", 
    "BF_EB_MAIN_OBJECTIVES_ALL_DOWN", 
    "BF_EB_MAIN_OBJECTIVES_ONE_DESTROYED", 
    "BF_EB_MAIN_OBJECTIVES_ONLY_ONE_LEFT", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_ATK", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_DEF", 
    "BF_EB_NEW_OBJECTIVE", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_ATK", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_DEF", 
    "BF_EB_RANK_UP", 
    "BF_EB_RECOVERY_CANCELED", 
    "BF_EB_RECOVERY_REQUESTED", 
    "BF_EB_RECOVERY_SUCCESSFUL", 
    "BF_EB_REINFORCEMENTS_ARRIVED", 
    "BF_EB_REINFORCEMENTS_CEASED", 
    "BF_EB_RETREAT_SUCCESSFUL", 
    "BF_EB_SPECIFIC_TIME", 
    "BF_EB_START_BATTLE", 
    "BF_EB_STOP_TICKING", 
    "BF_EB_TIME_OUT", 
    "BF_EB_VO_MESSAGES", 
    "BF_EB_WPN_ZONE_PROTECTION", 
    "BF_EB_ZONE_CAPTURED_ATK", 
    "BF_EB_ZONE_CAPTURED_DEF", 
    "BF_EB_ZONE_CONTESTED_ATK", 
    "BF_EB_ZONE_CONTESTED_DEF", 
    "EB_ABILITY_MINEFIELD_APPLY", 
    "EB_ABILITY_MINEFIELD_BLOCK", 
    "EB_ABILITY_MINEFIELD_HITS_TARGET", 
    "EB_ABILITY_RENOVATION_COMPLETED", 
    "EB_ABILITY_STEALTH_START", 
    "EB_ABILITY_STEALTH_STOP", 
    "EB_READY_FOR_DEPLOYMENT", 
    "EB_TANKS_UNLOCKED", 
    "EB_UI_ADD_TIME_EMERGENCE", 
    "EB_UI_CANNON_DESTRUCTION_CROSS", 
    "EB_UI_CANNON_DESTRUCTION_DISAPPEARANCE", 
    "EB_UI_CANNON_DESTRUCTION_EMERGENCE", 
    "EB_UI_REPPAIR_POINT_COMPLETED", 
    "EB_UI_REPPAIR_POINT_PROGRESS", 
    "EB_UI_REPPAIR_POINT_PROGRESS_STOP", 
    "EB_VO_RESERVE_UNLOCKED", 
    "EB_VO_RESERVE_UPGRADED", 
    "EB_VO_TANKS_UNLOCKED", 
    "EPIC_MSG_SOUNDS_ENABLED", 
    "EQUIPMENT_ACTIVATED", 
    "GAMEMODE_DEFAULT", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "GUI_MAIN_AWARD", 
    "GUI_REWARD_SCREEN", 
    "HANGAR", 
    "PROGRESS_PAGE_ENTER", 
    "PROGRESS_PAGE_EXIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_EpicGameNotificationsController__onEpicRoundFinished", 
    "_EpicGameNotificationsController__playSound", 
    "_EpicGameNotificationsController__selectSoundNotifObjDestroy", 
    "_getBaseNameByBaseId", 
    "_isPlayerLaneByBaseId", 
    "_setupNotificationMap", 
    "notify", 
    "onMessagePlaybackEnded", 
    "onMessagePlaybackHide", 
    "onMessagePlaybackPhaseStarted", 
    "onMessagePlaybackStarted", 
    "overtimeSoundTriggered", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController"
  ]
}

### gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController._EpicGameNotificationsController__onEpicRoundFinished

- Kind: method
- Signature: (self, winnerTeam, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "winnerTeam", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController._EpicGameNotificationsController__playSound

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController._EpicGameNotificationsController__selectSoundNotifObjDestroy

- Kind: method
- Signature: (self, componentSystem, type_, objectiveId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "componentSystem", 
      "type_", 
      "objectiveId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController._getBaseNameByBaseId

- Kind: method
- Signature: (self, sectorBaseId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectorBaseId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController._isPlayerLaneByBaseId

- Kind: method
- Signature: (self, componentSystem, sectorBaseId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentSystem", 
      "sectorBaseId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController._setupNotificationMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController.notify

- Kind: method
- Signature: (self, messageID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "messageID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController.onMessagePlaybackEnded

- Kind: method
- Signature: (self, messageID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "messageID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController.onMessagePlaybackHide

- Kind: method
- Signature: (self, messageID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "messageID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController.onMessagePlaybackPhaseStarted

- Kind: method
- Signature: (self, messageID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "messageID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController.onMessagePlaybackStarted

- Kind: method
- Signature: (self, messageID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "messageID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController.overtimeSoundTriggered

- Kind: method
- Signature: (self, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "val"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.GAME_MESSAGES_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BASE_CAPTURED", 
    "BASE_CAPTURED_POSITIVE", 
    "BASE_CONTESTED", 
    "BASE_CONTESTED_POSITIVE", 
    "CAPTURE_BASE", 
    "DEFAULT_MESSAGE_LENGTH", 
    "DEFEAT", 
    "DEFEND_BASE", 
    "DEFEND_OBJECTIVE", 
    "DESTROY_OBJECTIVE", 
    "DRAW", 
    "GAME_MESSAGE_PRIORITY_DEFAULT", 
    "GAME_MESSAGE_PRIORITY_END_GAME", 
    "GAME_MESSAGE_PRIORITY_HIGH", 
    "GAME_MESSAGE_PRIORITY_LOW", 
    "GENERAL_RANK_REACHED", 
    "HQ_BATTLE_STARTED", 
    "HQ_BATTLE_STARTED_POSITIVE", 
    "OBJECTIVE_DESTROYED", 
    "OBJECTIVE_DESTROYED_POSITIVE", 
    "OBJECTIVE_UNDER_ATTACK", 
    "OBJECTIVE_UNDER_ATTACK_POSITIVE", 
    "OVERTIME", 
    "RANK_UP", 
    "RETREAT", 
    "RETREAT_SUCCESSFUL", 
    "TIME_REMAINING", 
    "TIME_REMAINING_POSITIVE", 
    "UNLOCK_TANK_LEVEL", 
    "WIN", 
    "WITH_ADD_TIME", 
    "WITH_EVENT", 
    "WITH_HIDE", 
    "WITH_UNLOCK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_GameNotificationsController__eManager", 
    "_GameNotificationsController__start", 
    "_GameNotificationsController__ui", 
    "_notificationMap", 
    "_sessionProvider", 
    "_setupNotificationMap", 
    "clearViewComponents", 
    "getControllerID", 
    "getUI", 
    "onGameNotificationRecieved", 
    "onMessagePlaybackEnded", 
    "onMessagePlaybackHide", 
    "onMessagePlaybackPhaseStarted", 
    "onMessagePlaybackStarted", 
    "onTriggerDeactivated", 
    "setViewComponents", 
    "startControl", 
    "stopControl", 
    "translateMsgId"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController", 
    "TriggersManager.ITriggerListener"
  ]
}

### gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController._GameNotificationsController__start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController._setupNotificationMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.getUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.onMessagePlaybackEnded

- Kind: method
- Signature: (self, messageID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "messageID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.onMessagePlaybackHide

- Kind: method
- Signature: (self, messageID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "messageID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.onMessagePlaybackPhaseStarted

- Kind: method
- Signature: (self, messageID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "messageID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.onMessagePlaybackStarted

- Kind: method
- Signature: (self, messageID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "messageID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.onTriggerDeactivated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.translateMsgId

- Kind: method
- Signature: (self, msgId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msgId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_notification_ctrl.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.IViewComponentsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clearViewComponents", 
    "getControllerID", 
    "setViewComponents", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.game_notification_ctrl.IViewComponentsController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.IViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.IViewComponentsController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.IViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.IViewComponentsController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.IViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.IViewComponentsController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.IViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.IViewComponentsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_notification_ctrl.IViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_notification_ctrl.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.game_notification_ctrl.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.game_notification_ctrl.defaultdict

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

### gui.battle_control.controllers.game_notification_ctrl.g_playerEvents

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.game_notification_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.game_notification_ctrl.BF_EB_MAIN_OBJECTIVES_SOUND_NOTIFICATIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.game_notification_ctrl.EPIC_BATTLE_TEAM_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.game_notification_ctrl.EPIC_NOTIFICATION — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.game_notification_ctrl.EPIC_OVERTIME_SOUND_NOTIFICATIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.game_notification_ctrl.EPIC_SOUND — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController._EpicGameNotificationsController__onEpicRoundFinished (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController._EpicGameNotificationsController__playSound (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController._EpicGameNotificationsController__selectSoundNotifObjDestroy (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController._getBaseNameByBaseId (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController._isPlayerLaneByBaseId (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController._setupNotificationMap (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController.notify (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController.onMessagePlaybackEnded (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController.onMessagePlaybackHide (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController.onMessagePlaybackPhaseStarted (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController.onMessagePlaybackStarted (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController.overtimeSoundTriggered (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.EpicGameNotificationsController — INHERITS → gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController (Runtime class __bases__)
- gui.battle_control.controllers.game_notification_ctrl.GAME_MESSAGES_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController._GameNotificationsController__start (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController._setupNotificationMap (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.getUI (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.onMessagePlaybackEnded (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.onMessagePlaybackHide (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.onMessagePlaybackPhaseStarted (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.onMessagePlaybackStarted (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.onTriggerDeactivated (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController.translateMsgId (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController — INHERITS → TriggersManager.ITriggerListener (Runtime class __bases__)
- gui.battle_control.controllers.game_notification_ctrl.GameNotificationsController — INHERITS → gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.game_notification_ctrl.IViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.IViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.IViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.IViewComponentsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.IViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.IViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.IViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.IViewComponentsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.IViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.game_notification_ctrl.IViewComponentsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.game_notification_ctrl.IViewComponentsController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.game_notification_ctrl.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.battle_control.controllers.game_notification_ctrl — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.battle_control.controllers.game_notification_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.game_notification_ctrl — IMPORTS → Event (Runtime module namespace reference)
- gui.battle_control.controllers.game_notification_ctrl — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.battle_control.controllers.game_notification_ctrl — IMPORTS → TriggersManager (Runtime module namespace reference)
- gui.battle_control.controllers.game_notification_ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:18Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 58 relationships.
