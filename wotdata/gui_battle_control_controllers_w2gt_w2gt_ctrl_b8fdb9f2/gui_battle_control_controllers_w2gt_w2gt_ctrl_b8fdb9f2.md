# gui.battle_control.controllers.w2gt.w2gt_ctrl runtime API

- Module: gui.battle_control.controllers.w2gt.w2gt_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:47Z
- Symbols: 101
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.w2gt.w2gt_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "ACTION_MESSAGE_TYPE", 
    "ARENA_PERIOD", 
    "ArenaType", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "ClientActionMessage", 
    "Event", 
    "EventManager", 
    "ISettingsCore", 
    "IW2GTBattleController", 
    "IW2GTGameController", 
    "R", 
    "ROLE_TYPE", 
    "ROLE_TYPE_TO_LABEL", 
    "ResponseCodes", 
    "VEHICLE_CLASS_NAME", 
    "W2GTBattleController", 
    "W2GTDataMgr", 
    "W2GTPlugin", 
    "W2gtProgress", 
    "_DEFAULT_VEHICLE_ROLE", 
    "_NOT_MODIFIED_CODE", 
    "_RequestState", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "dependency", 
    "enum", 
    "g_messengerEvents", 
    "logging", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ACTION_MESSAGE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMMENDATIONS", 
    "DYN_SQUAD", 
    "ERROR", 
    "FAIRPLAY_WARNING", 
    "PLAYER", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ARENA_PERIOD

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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getMessage", 
    "getType", 
    "setMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatMessage"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_messages.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_messages.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage.setMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_messages.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.Event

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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.Event", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager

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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager"
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore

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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getCtrlScope", 
    "isActive", 
    "isArenaSuitable", 
    "onStageChanged"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaPeriodController", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController"
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController.isArenaSuitable

- Kind: method
- Signature: (self, arena)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arena"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getProgress", 
    "getTips", 
    "isEnabled", 
    "isEnabledByServer", 
    "saveProgress", 
    "w2gtConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.getProgress

- Kind: method
- Signature: (self, arenaUniqueID, playerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "playerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.getTips

- Kind: method
- Signature: (self, geometryName, gameplayID, vehRole, vehLevel, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "geometryName", 
      "gameplayID", 
      "vehRole", 
      "vehLevel", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController"
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.isEnabledByServer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController"
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.saveProgress

- Kind: method
- Signature: (self, arenaUniqueID, playerID, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "playerID", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5732, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.w2gtConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController"
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ROLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ATSPG_ASSAULT", 
    "ATSPG_SNIPER", 
    "ATSPG_SUPPORT", 
    "ATSPG_UNIVERSAL", 
    "HT_ASSAULT", 
    "HT_BREAK", 
    "HT_SUPPORT", 
    "HT_UNIVERSAL", 
    "LT_SCOUT", 
    "LT_SUPPORT", 
    "LT_UNIVERSAL", 
    "MT_ASSAULT", 
    "MT_SNIPER", 
    "MT_SUPPORT", 
    "MT_UNIVERSAL", 
    "NOT_DEFINED", 
    "SPG"
  ], 
  "bases": []
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.ResponseCodes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "ACCOUNT_ALREADY_APPLIED", 
    "ACCOUNT_ALREADY_INVITED", 
    "ACCOUNT_ALREADY_IN_CLAN", 
    "ACCOUNT_BANNED", 
    "ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "ACCOUNT_IN_COOLDOWN", 
    "ACCOUNT_IN_TRANSACTION", 
    "ACCOUNT_NOT_IN_CLAN", 
    "APPLICATION_DOES_NOT_EXIST", 
    "APPLICATION_IS_NOT_ACTIVE", 
    "AUTHENTIFICATION_ERROR", 
    "BAD_REQUEST", 
    "CLAN_ALREADY_DISBANDED", 
    "CLAN_DOES_NOT_EXIST", 
    "CLAN_IN_TRANSACTION", 
    "CLAN_IS_DISBANDED", 
    "CLAN_IS_FULL", 
    "CLAN_IS_NOT_ACTIVE", 
    "EXPORTER_DISABLED", 
    "EXPORTER_ERROR", 
    "GLOBAL_MAP_DISABLED", 
    "GLOBAL_MAP_ERROR", 
    "INVITE_DOES_NOT_EXIST", 
    "INVITE_IS_NOT_ACTIVE", 
    "NO_ERRORS", 
    "PERMISSION_DENIED", 
    "RATINGS_NOT_FOUND", 
    "RECRUITING_POLICY_MISMATCH", 
    "SPA_DISABLED", 
    "SPA_ERROR", 
    "STRONGHOLD_NOT_FOUND", 
    "TOO_MANY_APPLICATIONS", 
    "TOO_MANY_INVITES", 
    "UNKNOWN_ACCOUNT", 
    "UNKNOWN_ERROR", 
    "W2GT_ERROR", 
    "WGCCBE_DISABLED", 
    "WGCCBE_ERROR", 
    "WGCCFE_DISABLED", 
    "WGCCFE_ERROR", 
    "WGCG_ERROR", 
    "WGRS_DISABLED", 
    "WGRS_ERROR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.VEHICLE_CLASS_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_W2GTBattleController__clear", 
    "_W2GTBattleController__getVehicleRole", 
    "_W2GTBattleController__onPluginStageChanged", 
    "_W2GTBattleController__onServerSettingsSyncCompleted", 
    "_W2GTBattleController__sendClientMessages", 
    "_W2GTBattleController__settingsCore", 
    "_W2GTBattleController__tryInitializeData", 
    "_W2GTBattleController__tryRun", 
    "_W2GTBattleController__w2gtGameCtrl", 
    "getControllerID", 
    "invalidateArenaInfo", 
    "invalidatePeriodInfo", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "isActive", 
    "isArenaSuitable", 
    "setPeriodInfo", 
    "spaceLoadCompleted", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IW2GTBattleController"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_ctrl.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__getVehicleRole

- Kind: method
- Signature: (self, vehTypeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehTypeDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_ctrl.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__onPluginStageChanged

- Kind: method
- Signature: (self, stageID, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stageID", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_ctrl.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__onServerSettingsSyncCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_ctrl.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__sendClientMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_ctrl.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__tryInitializeData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__tryRun

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_ctrl.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_ctrl.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_ctrl.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.invalidatePeriodInfo

- Kind: method
- Signature: (self, period, endTime, length, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController", 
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
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_ctrl.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "flags", 
      "vInfoVO", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_ctrl.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_ctrl.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController"
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.isArenaSuitable

- Kind: method
- Signature: (self, arena)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arena"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_ctrl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.setPeriodInfo

- Kind: method
- Signature: (self, period, endTime, length, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController", 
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
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_ctrl.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.spaceLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_ctrl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_ctrl.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_ctrl.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_W2GTDataMgr__readData", 
    "_W2GTDataMgr__readZones", 
    "config", 
    "destroy", 
    "init", 
    "progress", 
    "zones"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr._W2GTDataMgr__readData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_data_mgr.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr._W2GTDataMgr__readZones

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_data_mgr.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr"
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_data_mgr.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr.init

- Kind: method
- Signature: (self, data, progress, w2gtConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "data", 
      "progress", 
      "w2gtConfig"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_data_mgr.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr"
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr.zones

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr"
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin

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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__addSubPlugin

- Kind: method
- Signature: (self, subPluginCls, period, stageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__changeSubPlugin

- Kind: method
- Signature: (self, period, stageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__destroyWaitedSubPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__getInitialStage

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__notify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__onSubPluginStageChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__removeSubPlugin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__setupStage

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__updateStage

- Kind: method
- Signature: (self, stageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__updateSubPlugin

- Kind: method
- Signature: (self, period, stageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin.initialize

- Kind: method
- Signature: (self, dataMgr, period, periodStartTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin.setDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin.updatePeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin", 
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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "asDict", 
    "isCapable", 
    "replace"
  ], 
  "bases": [
    "gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2gtProgress"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_data_mgr.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress.isCapable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress"
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress.replace

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16395, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_data_mgr.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl._NOT_MODIFIED_CODE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl._RequestState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IN_PROGRESS", 
    "NONE", 
    "RECEIVED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl._logger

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

### gui.battle_control.controllers.w2gt.w2gt_ctrl.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_ctrl.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- gui.battle_control.controllers.w2gt.w2gt_ctrl.ACTION_MESSAGE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage.getMessage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage.getType (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage.setMessage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ClientActionMessage — INHERITS → messenger.proto.interfaces.IChatMessage (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager.clear (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager.register (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager.hasAnyListener (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.Event — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.Event.clear (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.applySetting (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.applySettings (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.clear (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.fini (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.getSetting (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.init (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.packSettings (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.isReady (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.options (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore.storages (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController.isArenaSuitable (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController.isActive (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaPeriodController (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTBattleController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.getProgress (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.getTips (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.saveProgress (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.isEnabled (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.isEnabledByServer (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController.w2gtConfig (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.IW2GTGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.ResponseCodes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.VEHICLE_CLASS_NAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__clear (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__getVehicleRole (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__onPluginStageChanged (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__onServerSettingsSyncCompleted (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__sendClientMessages (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__tryInitializeData (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController._W2GTBattleController__tryRun (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.invalidateArenaInfo (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.invalidatePeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.invalidateVehicleStatus (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.isArenaSuitable (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.setPeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.spaceLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController.isActive (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTBattleController — INHERITS → gui.battle_control.arena_info.interfaces.IW2GTBattleController (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr._W2GTDataMgr__readData (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr._W2GTDataMgr__readZones (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr.destroy (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr.init (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr.config (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr.progress (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr.zones (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTDataMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__addSubPlugin (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__changeSubPlugin (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__destroyWaitedSubPlugins (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__getInitialStage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__notify (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__onSubPluginStageChanged (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__removeSubPlugin (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__setupStage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__updateStage (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin._W2GTPlugin__updateSubPlugin (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin.clear (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin.initialize (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin.setDestroyed (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin.updatePeriod (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2GTPlugin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress.asDict (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress.replace (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress.isCapable (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_ctrl.W2gtProgress — INHERITS → gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2gtProgress (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl._RequestState — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.w2gt.w2gt_ctrl — IMPORTS → ArenaType (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_ctrl — IMPORTS → enum (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_ctrl — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_ctrl — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_control.controllers.w2gt.w2gt_ctrl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:47Z | runtime_introspection | Read-only REPL inventory: 101 symbols and 104 relationships.
