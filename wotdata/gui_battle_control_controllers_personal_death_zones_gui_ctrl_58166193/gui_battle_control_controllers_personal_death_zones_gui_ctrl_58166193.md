# gui.battle_control.controllers.personal_death_zones_gui_ctrl runtime API

- Module: gui.battle_control.controllers.personal_death_zones_gui_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:23Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.personal_death_zones_gui_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "Event", 
    "EventManager", 
    "IBattleController", 
    "PersonalDeathZonesGUIController", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "weakref"
  ]
}

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.Event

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

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.Event", 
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

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager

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

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager", 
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

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager"
}

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager", 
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

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController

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

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController", 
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

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController", 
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

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController", 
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

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_updateWarningNotification", 
    "enteredDeathZones", 
    "getControllerID", 
    "onPlayerEntered", 
    "onPlayerLeft", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController._updateWarningNotification

- Kind: method
- Signature: (self, zone, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "zone", 
      "visible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_death_zones_gui_ctrl.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.enteredDeathZones

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController"
}

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_death_zones_gui_ctrl.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.onPlayerEntered

- Kind: method
- Signature: (self, deathZone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deathZone"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_death_zones_gui_ctrl.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.onPlayerLeft

- Kind: method
- Signature: (self, deathZone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deathZone"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_death_zones_gui_ctrl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_death_zones_gui_ctrl.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_death_zones_gui_ctrl.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.personal_death_zones_gui_ctrl.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.personal_death_zones_gui_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager — DECLARES_METHOD → gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager.clear (Runtime class dictionary)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager — DECLARES_METHOD → gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager.register (Runtime class dictionary)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager — DECLARES_PROPERTY → gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager.hasAnyListener (Runtime property descriptor)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.Event — DECLARES_METHOD → gui.battle_control.controllers.personal_death_zones_gui_ctrl.Event.clear (Runtime class dictionary)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.IBattleController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController — DECLARES_METHOD → gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController._updateWarningNotification (Runtime class dictionary)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController — DECLARES_METHOD → gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController — DECLARES_METHOD → gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.onPlayerEntered (Runtime class dictionary)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController — DECLARES_METHOD → gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.onPlayerLeft (Runtime class dictionary)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController — DECLARES_METHOD → gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController — DECLARES_METHOD → gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController — DECLARES_PROPERTY → gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController.enteredDeathZones (Runtime property descriptor)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl.PersonalDeathZonesGUIController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.personal_death_zones_gui_ctrl — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:23Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 21 relationships.
