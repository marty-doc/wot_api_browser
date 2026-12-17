# gui.battle_control.controllers.game_restrictions_msgs_ctrl runtime API

- Module: gui.battle_control.controllers.game_restrictions_msgs_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:18Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.game_restrictions_msgs_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "GameRestrictionsMessagesController", 
    "IBattleController", 
    "MessengerEntry", 
    "Notifiable", 
    "R", 
    "SimpleNotifier", 
    "_MAX_TIME", 
    "absolute_import", 
    "backport", 
    "createGameRestrictionsMessagesController", 
    "g_settings", 
    "getArenaStartTime", 
    "getArenaUniqueID", 
    "getAvatarPlayLimits", 
    "getTimeOnArena", 
    "time", 
    "time_utils"
  ]
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "CURFEW", 
    "DAILY", 
    "ONE_MIN", 
    "SESSION", 
    "THREE_MIN", 
    "TIME_RESERVE", 
    "TWO_MIN", 
    "WEEKLY", 
    "_GameRestrictionsMessagesController__getClosestSessionTimeNotification", 
    "_GameRestrictionsMessagesController__getCurfew", 
    "_GameRestrictionsMessagesController__getDailyPlayTimeLeft", 
    "_GameRestrictionsMessagesController__getNotificationStr", 
    "_GameRestrictionsMessagesController__getSessionPlayTimeLeft", 
    "_GameRestrictionsMessagesController__getTimeLeft", 
    "_GameRestrictionsMessagesController__getTimeLeftPriority", 
    "_GameRestrictionsMessagesController__getWeeklyPlayTimeLeft", 
    "_GameRestrictionsMessagesController__onBanNotifyHandler", 
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getClosestSessionTimeNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_restrictions_msgs_ctrl.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getCurfew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_restrictions_msgs_ctrl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_restrictions_msgs_ctrl.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getNotificationStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_restrictions_msgs_ctrl.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getSessionPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_restrictions_msgs_ctrl.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_restrictions_msgs_ctrl.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getTimeLeftPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_restrictions_msgs_ctrl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_restrictions_msgs_ctrl.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__onBanNotifyHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_restrictions_msgs_ctrl.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_restrictions_msgs_ctrl.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_restrictions_msgs_ctrl.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_restrictions_msgs_ctrl.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController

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

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController", 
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

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController", 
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

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController", 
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

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.SimpleNotifier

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

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.game_restrictions_msgs_ctrl.SimpleNotifier", 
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

### gui.battle_control.controllers.game_restrictions_msgs_ctrl._MAX_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.createGameRestrictionsMessagesController

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/game_restrictions_msgs_ctrl.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.getArenaStartTime

- Kind: function
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaUniqueID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.getArenaUniqueID

- Kind: function
- Signature: (avatar=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "avatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/avatar_getter.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.getAvatarPlayLimits

- Kind: function
- Signature: (avatar=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "avatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/avatar_getter.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.game_restrictions_msgs_ctrl.getTimeOnArena

- Kind: function
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaUniqueID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4458, 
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

- gui.battle_control.controllers.game_restrictions_msgs_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController — DECLARES_METHOD → gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getClosestSessionTimeNotification (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController — DECLARES_METHOD → gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getCurfew (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController — DECLARES_METHOD → gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getDailyPlayTimeLeft (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController — DECLARES_METHOD → gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getNotificationStr (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController — DECLARES_METHOD → gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getSessionPlayTimeLeft (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController — DECLARES_METHOD → gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getTimeLeft (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController — DECLARES_METHOD → gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getTimeLeftPriority (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController — DECLARES_METHOD → gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController — DECLARES_METHOD → gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController._GameRestrictionsMessagesController__onBanNotifyHandler (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController — DECLARES_METHOD → gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController — DECLARES_METHOD → gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController — DECLARES_METHOD → gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.GameRestrictionsMessagesController — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.IBattleController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable — DECLARES_METHOD → gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable.addNotificator (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable — DECLARES_METHOD → gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable.addNotificators (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable — DECLARES_METHOD → gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable.clearNotification (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable — DECLARES_METHOD → gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable.startNotification (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable — DECLARES_METHOD → gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable.stopNotification (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.SimpleNotifier — DECLARES_METHOD → gui.battle_control.controllers.game_restrictions_msgs_ctrl.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl — IMPORTS → messenger.MessengerEntry (Runtime module namespace reference)
- gui.battle_control.controllers.game_restrictions_msgs_ctrl — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:18Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 31 relationships.
