# gui.battle_control.controllers.arena_border_ctrl runtime API

- Module: gui.battle_control.controllers.arena_border_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:02Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.arena_border_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ArenaBorderController", 
    "BATTLE_CTRL_ID", 
    "BattleRoyaleBorderCtrl", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "GameEvent", 
    "GuiColorsLoader", 
    "IArenaLoadController", 
    "ISettingsCore", 
    "Math", 
    "_DISPLAY_MODE", 
    "_SHOW_MODE", 
    "absolute_import", 
    "dependency", 
    "division", 
    "g_eventBus", 
    "settings_constants"
  ]
}

### gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ArenaBorderController__getCurrentColor", 
    "_ArenaBorderController__handleShowExtendedInfo", 
    "_ArenaBorderController__onSettingsChanged", 
    "_applySetting", 
    "getControllerID", 
    "getDrawType", 
    "settingsCore", 
    "spaceLoadCompleted", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

### gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController._ArenaBorderController__getCurrentColor

- Kind: method
- Signature: (self, colorBlind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "colorBlind"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_border_ctrl.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController._ArenaBorderController__handleShowExtendedInfo

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_border_ctrl.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController._ArenaBorderController__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_border_ctrl.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController._applySetting

- Kind: method
- Signature: (self, showMode, drawType, color)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "showMode", 
      "drawType", 
      "color"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_border_ctrl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_border_ctrl.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController.getDrawType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_border_ctrl.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController.spaceLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_border_ctrl.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_border_ctrl.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_border_ctrl.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_border_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.arena_border_ctrl.BattleRoyaleBorderCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_applySetting"
  ], 
  "bases": [
    "gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController"
  ]
}

### gui.battle_control.controllers.arena_border_ctrl.BattleRoyaleBorderCtrl._applySetting

- Kind: method
- Signature: (self, showMode, _, color)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.BattleRoyaleBorderCtrl", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "showMode", 
      "_", 
      "color"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_border_ctrl.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_border_ctrl.EVENT_BUS_SCOPE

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

### gui.battle_control.controllers.arena_border_ctrl.GameEvent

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

### gui.battle_control.controllers.arena_border_ctrl.IArenaLoadController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "arenaLoadCompleted", 
    "getCtrlScope", 
    "spaceLoadCompleted", 
    "spaceLoadStarted", 
    "updateSpaceLoadProgress"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

### gui.battle_control.controllers.arena_border_ctrl.IArenaLoadController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_border_ctrl.IArenaLoadController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_border_ctrl.IArenaLoadController.spaceLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_border_ctrl.IArenaLoadController.spaceLoadStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_border_ctrl.IArenaLoadController.updateSpaceLoadProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.IArenaLoadController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_border_ctrl.ISettingsCore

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

### gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_border_ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.arena_border_ctrl._DISPLAY_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "TYPE_DOTTED", 
    "TYPE_HIDE", 
    "TYPE_WALL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.arena_border_ctrl._SHOW_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALWAYS_HIDE", 
    "HIDE", 
    "SHOW_ALWAYS", 
    "SHOW_BY_ALT_PRESS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController._ArenaBorderController__getCurrentColor (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController._ArenaBorderController__handleShowExtendedInfo (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController._ArenaBorderController__onSettingsChanged (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController._applySetting (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController.getDrawType (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController.spaceLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.controllers.arena_border_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.arena_border_ctrl.BattleRoyaleBorderCtrl — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.BattleRoyaleBorderCtrl._applySetting (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.BattleRoyaleBorderCtrl — INHERITS → gui.battle_control.controllers.arena_border_ctrl.ArenaBorderController (Runtime class __bases__)
- gui.battle_control.controllers.arena_border_ctrl.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.arena_border_ctrl.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.battle_control.controllers.arena_border_ctrl.IArenaLoadController — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.IArenaLoadController.arenaLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.IArenaLoadController — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.IArenaLoadController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.IArenaLoadController — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.IArenaLoadController.spaceLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.IArenaLoadController — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.IArenaLoadController.spaceLoadStarted (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.IArenaLoadController — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.IArenaLoadController.updateSpaceLoadProgress (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.IArenaLoadController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.battle_control.controllers.arena_border_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.applySetting (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.applySettings (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.clear (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.fini (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.getSetting (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.init (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.packSettings (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.arena_border_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.battle_control.controllers.arena_border_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.isReady (Runtime property descriptor)
- gui.battle_control.controllers.arena_border_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.options (Runtime property descriptor)
- gui.battle_control.controllers.arena_border_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.battle_control.controllers.arena_border_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.arena_border_ctrl.ISettingsCore.storages (Runtime property descriptor)
- gui.battle_control.controllers.arena_border_ctrl.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.arena_border_ctrl._DISPLAY_MODE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.arena_border_ctrl._SHOW_MODE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.arena_border_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.arena_border_ctrl — IMPORTS → Math (Runtime module namespace reference)
- gui.battle_control.controllers.arena_border_ctrl — IMPORTS → account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- gui.battle_control.controllers.arena_border_ctrl — IMPORTS → gui.doc_loaders.GuiColorsLoader (Runtime module namespace reference)
- gui.battle_control.controllers.arena_border_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:02Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 50 relationships.
