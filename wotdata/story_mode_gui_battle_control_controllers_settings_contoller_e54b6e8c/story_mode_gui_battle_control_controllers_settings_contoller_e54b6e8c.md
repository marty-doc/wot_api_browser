# story_mode.gui.battle_control.controllers.settings_contoller runtime API

- Module: story_mode.gui.battle_control.controllers.settings_contoller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:59Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### story_mode.gui.battle_control.controllers.settings_contoller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "IOverrideSettingsController", 
    "ISettingsCache", 
    "ISettingsCore", 
    "OverrideControlModel", 
    "OverrideSettingsController", 
    "OverrideSettingsModel", 
    "ResMgr", 
    "TabSettingsModel", 
    "_overrideControlSchema", 
    "_overrideSettingsSchema", 
    "_tabSettingsSchema", 
    "absolute_import", 
    "dependency", 
    "fields", 
    "models", 
    "schemas", 
    "section2dict", 
    "typing", 
    "validate"
  ]
}

### story_mode.gui.battle_control.controllers.settings_contoller.BATTLE_CTRL_ID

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

### story_mode.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "defaultTab", 
    "disabledTabs", 
    "getCtrlScope"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

### story_mode.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController.defaultTab

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController"
}

### story_mode.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController.disabledTabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController"
}

### story_mode.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "delSettings", 
    "fini", 
    "getSectionSettings", 
    "getSetting", 
    "getVersion", 
    "init", 
    "isSynced", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "setSectionSettings", 
    "setSettings", 
    "setVersion", 
    "settings", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.delSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.getSectionSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.getSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.getVersion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.isSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.setSectionSettings

- Kind: method
- Signature: (self, section, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.setVersion

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache"
}

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache", 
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
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache"
}

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore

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

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore", 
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

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore", 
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

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore", 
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

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore", 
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

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore", 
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

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore", 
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

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore", 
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

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore", 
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

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore", 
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

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore", 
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

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore", 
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

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore", 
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

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore", 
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

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore", 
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

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore", 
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

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore"
}

### story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore", 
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

### story_mode.gui.battle_control.controllers.settings_contoller.OverrideControlModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "group", 
    "option", 
    "storage", 
    "value"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_OVERRIDE_SETTINGS_PATH", 
    "_OverrideSettingsController__onSettingsReady", 
    "_data", 
    "defaultTab", 
    "disabledTabs", 
    "getControllerID", 
    "settingsCache", 
    "settingsCore", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IOverrideSettingsController"
  ]
}

### story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController._OverrideSettingsController__onSettingsReady

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/settings_contoller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController.defaultTab

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController"
}

### story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController.disabledTabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController"
}

### story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/settings_contoller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/settings_contoller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/settings_contoller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "overrides", 
    "tabSettings"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode.gui.battle_control.controllers.settings_contoller.TabSettingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "defaultTab", 
    "disabledTabs"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode.gui.battle_control.controllers.settings_contoller.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController.getCtrlScope (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController — DECLARES_PROPERTY → story_mode.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController.defaultTab (Runtime property descriptor)
- story_mode.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController — DECLARES_PROPERTY → story_mode.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController.disabledTabs (Runtime property descriptor)
- story_mode.gui.battle_control.controllers.settings_contoller.IOverrideSettingsController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.clear (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.delSettings (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.fini (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.getSectionSettings (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.getSetting (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.getVersion (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.init (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.isSynced (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.setSectionSettings (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.setSettings (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.setVersion (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.update (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache — DECLARES_PROPERTY → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.settings (Runtime property descriptor)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache — DECLARES_PROPERTY → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache.waitForSync (Runtime property descriptor)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.applySetting (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.applySettings (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.applyStorages (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.clear (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.clearStorages (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.confirmChanges (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.fini (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.getSetting (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.init (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.packSettings (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.previewSetting (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.revertSettings (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore — DECLARES_PROPERTY → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.interfaceScale (Runtime property descriptor)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore — DECLARES_PROPERTY → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.isReady (Runtime property descriptor)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore — DECLARES_PROPERTY → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.options (Runtime property descriptor)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore — DECLARES_PROPERTY → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.serverSettings (Runtime property descriptor)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore — DECLARES_PROPERTY → story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore.storages (Runtime property descriptor)
- story_mode.gui.battle_control.controllers.settings_contoller.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.settings_contoller.OverrideControlModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController._OverrideSettingsController__onSettingsReady (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController.getControllerID (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController.startControl (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController.stopControl (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController — DECLARES_PROPERTY → story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController.defaultTab (Runtime property descriptor)
- story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController — DECLARES_PROPERTY → story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController.disabledTabs (Runtime property descriptor)
- story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsController — INHERITS → gui.battle_control.arena_info.interfaces.IOverrideSettingsController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.settings_contoller.OverrideSettingsModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.settings_contoller.TabSettingsModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.settings_contoller — IMPORTS → ResMgr (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.settings_contoller — IMPORTS → dict2model.fields (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.settings_contoller — IMPORTS → dict2model.models (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.settings_contoller — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.settings_contoller — IMPORTS → dict2model.validate (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.settings_contoller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.settings_contoller — IMPORTS → section2dict (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.settings_contoller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:59Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 60 relationships.
