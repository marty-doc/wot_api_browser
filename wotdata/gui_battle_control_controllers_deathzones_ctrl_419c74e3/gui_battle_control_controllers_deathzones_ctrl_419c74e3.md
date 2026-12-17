# gui.battle_control.controllers.deathzones_ctrl runtime API

- Module: gui.battle_control.controllers.deathzones_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:12Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.deathzones_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "DeathZonesController", 
    "IArenaLoadController", 
    "_TimersData", 
    "absolute_import", 
    "namedtuple", 
    "viewvalues"
  ]
}

### gui.battle_control.controllers.deathzones_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.deathzones_ctrl.DeathZonesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl", 
    "updateDeathZoneWarningNotification"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

### gui.battle_control.controllers.deathzones_ctrl.DeathZonesController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl.DeathZonesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/deathzones_ctrl.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.deathzones_ctrl.DeathZonesController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl.DeathZonesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/deathzones_ctrl.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.deathzones_ctrl.DeathZonesController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl.DeathZonesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/deathzones_ctrl.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.deathzones_ctrl.DeathZonesController.updateDeathZoneWarningNotification

- Kind: method
- Signature: (self, zoneId, show, timeToStrike, waveDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl.DeathZonesController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "zoneId", 
      "show", 
      "timeToStrike", 
      "waveDuration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/deathzones_ctrl.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController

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

### gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController", 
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

### gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController", 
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

### gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController.spaceLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController", 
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

### gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController.spaceLoadStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController", 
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

### gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController.updateSpaceLoadProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController", 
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

### gui.battle_control.controllers.deathzones_ctrl._TimersData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_TimersData(timeToStrike, waveDuration)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "timeToStrike", 
    "waveDuration"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_control.controllers.deathzones_ctrl._TimersData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl._TimersData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.deathzones_ctrl._TimersData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _TimersData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl._TimersData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.deathzones_ctrl._TimersData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _TimersData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl._TimersData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.deathzones_ctrl._TimersData.timeToStrike

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl._TimersData"
}

### gui.battle_control.controllers.deathzones_ctrl._TimersData.waveDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.deathzones_ctrl._TimersData"
}

### gui.battle_control.controllers.deathzones_ctrl.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.deathzones_ctrl.viewvalues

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
    "first_line": 296, 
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

- gui.battle_control.controllers.deathzones_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.deathzones_ctrl.DeathZonesController — DECLARES_METHOD → gui.battle_control.controllers.deathzones_ctrl.DeathZonesController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl.DeathZonesController — DECLARES_METHOD → gui.battle_control.controllers.deathzones_ctrl.DeathZonesController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl.DeathZonesController — DECLARES_METHOD → gui.battle_control.controllers.deathzones_ctrl.DeathZonesController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl.DeathZonesController — DECLARES_METHOD → gui.battle_control.controllers.deathzones_ctrl.DeathZonesController.updateDeathZoneWarningNotification (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl.DeathZonesController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController — DECLARES_METHOD → gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController.arenaLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController — DECLARES_METHOD → gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController — DECLARES_METHOD → gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController.spaceLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController — DECLARES_METHOD → gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController.spaceLoadStarted (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController — DECLARES_METHOD → gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController.updateSpaceLoadProgress (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl.IArenaLoadController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.battle_control.controllers.deathzones_ctrl._TimersData — DECLARES_METHOD → gui.battle_control.controllers.deathzones_ctrl._TimersData._asdict (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl._TimersData — DECLARES_METHOD → gui.battle_control.controllers.deathzones_ctrl._TimersData._make (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl._TimersData — DECLARES_METHOD → gui.battle_control.controllers.deathzones_ctrl._TimersData._replace (Runtime class dictionary)
- gui.battle_control.controllers.deathzones_ctrl._TimersData — DECLARES_PROPERTY → gui.battle_control.controllers.deathzones_ctrl._TimersData.timeToStrike (Runtime property descriptor)
- gui.battle_control.controllers.deathzones_ctrl._TimersData — DECLARES_PROPERTY → gui.battle_control.controllers.deathzones_ctrl._TimersData.waveDuration (Runtime property descriptor)
- gui.battle_control.controllers.deathzones_ctrl._TimersData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.deathzones_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:12Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 19 relationships.
