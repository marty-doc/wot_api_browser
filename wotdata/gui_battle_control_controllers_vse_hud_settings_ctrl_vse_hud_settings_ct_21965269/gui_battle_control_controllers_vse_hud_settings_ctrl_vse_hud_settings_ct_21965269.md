# gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl runtime API

- Module: gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:46Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AllyListClientModel", 
    "BATTLE_CTRL_ID", 
    "BattleCommunicationModel", 
    "ChatModel", 
    "CountdownClientModel", 
    "EnemyListClientModel", 
    "Event", 
    "EventManager", 
    "IVSEHUDSettingsController", 
    "ItemSettingsTypes", 
    "MinimapClientModel", 
    "PrimaryObjectiveClientModel", 
    "ProgressCounterClientModel", 
    "RespawnHUDClientModel", 
    "SecondaryObjectiveClientModel", 
    "SettingsTypes", 
    "VSEHUDSettingsController", 
    "WidgetType", 
    "_logger", 
    "absolute_import", 
    "getPveHudLogger", 
    "typing"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.AllyListClientModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "highlightElite", 
    "showFrags", 
    "showVehicleTypeIcon"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.BattleCommunicationModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "hide"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.ChatModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "hide"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "battleStartMessage", 
    "getBattleStartMessage", 
    "getHeader", 
    "getSubheader", 
    "header", 
    "subheader"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel.getBattleStartMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/countdown.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel.getHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/countdown.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel.getSubheader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/countdown.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EnemyListClientModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "highlightElite", 
    "showSpottedIcon"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.Event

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

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.Event", 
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

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager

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

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager", 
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

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager"
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager", 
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

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getItemSettings", 
    "getSettings", 
    "onItemSettingsChanged", 
    "onSettingsChanged", 
    "setItemSettings", 
    "setSettings"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController.getItemSettings

- Kind: method
- Signature: (self, settingsID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settingsID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController.getSettings

- Kind: method
- Signature: (self, settingsID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settingsID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController.setItemSettings

- Kind: method
- Signature: (self, settingsID, itemID, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "settingsID", 
      "itemID", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController.setSettings

- Kind: method
- Signature: (self, settingsID, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settingsID", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.MinimapClientModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "animationDurationPerMeter", 
    "canToggleFullMap", 
    "maximumAnimationDuration", 
    "minimumAnimationDistance", 
    "minimumAnimationDuration", 
    "showGrid"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "countdownSound", 
    "countdownTimer", 
    "failure", 
    "failureIcon", 
    "failureSound", 
    "getFailure", 
    "getHeader", 
    "getSubheader", 
    "getSuccess", 
    "header", 
    "id", 
    "remindSound", 
    "remindTimers", 
    "startSound", 
    "subheader", 
    "success", 
    "successIcon", 
    "successSound"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel.getFailure

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/primary_objective.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel.getHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/primary_objective.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel.getSubheader

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/primary_objective.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel.getSuccess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/primary_objective.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.ProgressCounterClientModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getHeader", 
    "header", 
    "icon", 
    "id"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.ProgressCounterClientModel.getHeader

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.ProgressCounterClientModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/progress_counter.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "battleOverHeader", 
    "battleOverSound", 
    "battleOverSubheader", 
    "dynamicRespawnHeader", 
    "dynamicRespawnSound", 
    "dynamicRespawnSubheader", 
    "getBattleOverHeader", 
    "getBattleOverSubheader", 
    "getDynamicRespawnHeader", 
    "getDynamicRespawnSubheader", 
    "getStaticRespawnHeader", 
    "getStaticRespawnSubheader", 
    "showLivesInAlliesList", 
    "showLivesInTankPanel", 
    "staticRespawnHeader", 
    "staticRespawnSound", 
    "staticRespawnSubheader"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getBattleOverHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/respawn_hud.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getBattleOverSubheader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/respawn_hud.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getDynamicRespawnHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/respawn_hud.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getDynamicRespawnSubheader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/respawn_hud.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getStaticRespawnHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/respawn_hud.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getStaticRespawnSubheader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/respawn_hud.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.SecondaryObjectiveClientModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "countdownSound", 
    "countdownTimer", 
    "failureSound", 
    "getHeader", 
    "getSubheader", 
    "header", 
    "icon", 
    "id", 
    "startSound", 
    "subheader", 
    "successSound"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.SecondaryObjectiveClientModel.getHeader

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.SecondaryObjectiveClientModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/secondary_objective.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.SecondaryObjectiveClientModel.getSubheader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.SecondaryObjectiveClientModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/secondary_objective.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_eManager", 
    "_settings", 
    "getControllerID", 
    "getItemSettings", 
    "getSettings", 
    "onItemSettingsChanged", 
    "onSettingsChanged", 
    "setItemSettings", 
    "setSettings", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/vse_hud_settings_ctrl.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.getItemSettings

- Kind: method
- Signature: (self, settingsID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settingsID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/vse_hud_settings_ctrl.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.getSettings

- Kind: method
- Signature: (self, settingsID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settingsID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/vse_hud_settings_ctrl.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.setItemSettings

- Kind: method
- Signature: (self, settingsID, itemID, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "settingsID", 
      "itemID", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/vse_hud_settings_ctrl.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.setSettings

- Kind: method
- Signature: (self, settingsID, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settingsID", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/vse_hud_settings_ctrl.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/vse_hud_settings_ctrl.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/vse_hud_settings_ctrl.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.WidgetType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ALLY_LIST", 
    "BATTLE_COMMUNICATION", 
    "CHAT", 
    "COUNTDOWN", 
    "ENEMY_LIST", 
    "MINIMAP", 
    "PRIMARY_OBJECTIVE", 
    "PROGRESS_COUNTER", 
    "RESPAWN_HUD", 
    "SECONDARY_OBJECTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl._logger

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

### gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.getPveHudLogger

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
    "filename": "scripts/common/pve_battle_hud.py", 
    "first_line": 11, 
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

- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.AllyListClientModel — INHERITS → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.BattleCommunicationModel — INHERITS → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.ChatModel — INHERITS → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel.getBattleStartMessage (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel.getHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel.getSubheader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.CountdownClientModel — INHERITS → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EnemyListClientModel — INHERITS → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager.clear (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager.register (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager — DECLARES_PROPERTY → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager.hasAnyListener (Runtime property descriptor)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.Event — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.Event.clear (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController.getItemSettings (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController.getSettings (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController.setItemSettings (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController.setSettings (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.IVSEHUDSettingsController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.MinimapClientModel — INHERITS → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel.getFailure (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel.getHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel.getSubheader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel.getSuccess (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.PrimaryObjectiveClientModel — INHERITS → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.ProgressCounterClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.ProgressCounterClientModel.getHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.ProgressCounterClientModel — INHERITS → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getBattleOverHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getBattleOverSubheader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getDynamicRespawnHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getDynamicRespawnSubheader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getStaticRespawnHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel.getStaticRespawnSubheader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.RespawnHUDClientModel — INHERITS → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.SecondaryObjectiveClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.SecondaryObjectiveClientModel.getHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.SecondaryObjectiveClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.SecondaryObjectiveClientModel.getSubheader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.SecondaryObjectiveClientModel — INHERITS → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.getItemSettings (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.getSettings (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.setItemSettings (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.setSettings (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.VSEHUDSettingsController — INHERITS → gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl.WidgetType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:46Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 49 relationships.
