# gui.battle_control.controllers.spam_protection.battle_spam_ctrl runtime API

- Module: gui.battle_control.controllers.spam_protection.battle_spam_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:35Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.spam_protection.battle_spam_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattleSpamController", 
    "IBattleSpamController", 
    "SPAM_COOLDOWNS", 
    "SpamCooldownManager", 
    "SpamEvents", 
    "absolute_import", 
    "typing"
  ]
}

### gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BattleSpamController__filterEvent", 
    "filterAllyHitMessage", 
    "filterAutoShootTracerSound", 
    "filterFullscreenEffects", 
    "filterMarkersHitState", 
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IBattleSpamController"
  ]
}

### gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController._BattleSpamController__filterEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "eventKey", 
      "adjustCooldown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/spam_protection/battle_spam_ctrl.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController.filterAllyHitMessage

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spam_protection/battle_spam_ctrl.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController.filterAutoShootTracerSound

- Kind: method
- Signature: (self, attackerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attackerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spam_protection/battle_spam_ctrl.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController.filterFullscreenEffects

- Kind: method
- Signature: (self, attackerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attackerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spam_protection/battle_spam_ctrl.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController.filterMarkersHitState

- Kind: method
- Signature: (self, targetID, stateKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "stateKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spam_protection/battle_spam_ctrl.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spam_protection/battle_spam_ctrl.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spam_protection/battle_spam_ctrl.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spam_protection/battle_spam_ctrl.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spam_protection.battle_spam_ctrl.IBattleSpamController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "filterAllyHitMessage", 
    "filterAutoShootTracerSound", 
    "filterFullscreenEffects", 
    "filterMarkersHitState"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.spam_protection.battle_spam_ctrl.IBattleSpamController.filterAllyHitMessage

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spam_protection.battle_spam_ctrl.IBattleSpamController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spam_protection.battle_spam_ctrl.IBattleSpamController.filterAutoShootTracerSound

- Kind: method
- Signature: (self, attackerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spam_protection.battle_spam_ctrl.IBattleSpamController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attackerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spam_protection.battle_spam_ctrl.IBattleSpamController.filterFullscreenEffects

- Kind: method
- Signature: (self, attackerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spam_protection.battle_spam_ctrl.IBattleSpamController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attackerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spam_protection.battle_spam_ctrl.IBattleSpamController.filterMarkersHitState

- Kind: method
- Signature: (self, targetID, stateKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spam_protection.battle_spam_ctrl.IBattleSpamController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "stateKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 786, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spam_protection.battle_spam_ctrl.SpamCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "destroy", 
    "isInProcess", 
    "process"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.spam_protection.battle_spam_ctrl.SpamCooldownManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spam_protection.battle_spam_ctrl.SpamCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spam_protection/cooldown_manager.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spam_protection.battle_spam_ctrl.SpamCooldownManager.isInProcess

- Kind: method
- Signature: (self, eventKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spam_protection.battle_spam_ctrl.SpamCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spam_protection/cooldown_manager.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spam_protection.battle_spam_ctrl.SpamCooldownManager.process

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spam_protection.battle_spam_ctrl.SpamCooldownManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventKey", 
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/spam_protection/cooldown_manager.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spam_protection.battle_spam_ctrl.SpamEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALLY_HIT_MESSAGE", 
    "AUTO_SHOOT_TRACER_SOUND", 
    "FULLSCREEN_EFFECT", 
    "MARKERS_HIT_STATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController — DECLARES_METHOD → gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController._BattleSpamController__filterEvent (Runtime class dictionary)
- gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController — DECLARES_METHOD → gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController.filterAllyHitMessage (Runtime class dictionary)
- gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController — DECLARES_METHOD → gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController.filterAutoShootTracerSound (Runtime class dictionary)
- gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController — DECLARES_METHOD → gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController.filterFullscreenEffects (Runtime class dictionary)
- gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController — DECLARES_METHOD → gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController.filterMarkersHitState (Runtime class dictionary)
- gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController — DECLARES_METHOD → gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController — DECLARES_METHOD → gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController — DECLARES_METHOD → gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.spam_protection.battle_spam_ctrl.BattleSpamController — INHERITS → gui.battle_control.arena_info.interfaces.IBattleSpamController (Runtime class __bases__)
- gui.battle_control.controllers.spam_protection.battle_spam_ctrl.IBattleSpamController — DECLARES_METHOD → gui.battle_control.controllers.spam_protection.battle_spam_ctrl.IBattleSpamController.filterAllyHitMessage (Runtime class dictionary)
- gui.battle_control.controllers.spam_protection.battle_spam_ctrl.IBattleSpamController — DECLARES_METHOD → gui.battle_control.controllers.spam_protection.battle_spam_ctrl.IBattleSpamController.filterAutoShootTracerSound (Runtime class dictionary)
- gui.battle_control.controllers.spam_protection.battle_spam_ctrl.IBattleSpamController — DECLARES_METHOD → gui.battle_control.controllers.spam_protection.battle_spam_ctrl.IBattleSpamController.filterFullscreenEffects (Runtime class dictionary)
- gui.battle_control.controllers.spam_protection.battle_spam_ctrl.IBattleSpamController — DECLARES_METHOD → gui.battle_control.controllers.spam_protection.battle_spam_ctrl.IBattleSpamController.filterMarkersHitState (Runtime class dictionary)
- gui.battle_control.controllers.spam_protection.battle_spam_ctrl.IBattleSpamController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.spam_protection.battle_spam_ctrl.SpamCooldownManager — DECLARES_METHOD → gui.battle_control.controllers.spam_protection.battle_spam_ctrl.SpamCooldownManager.destroy (Runtime class dictionary)
- gui.battle_control.controllers.spam_protection.battle_spam_ctrl.SpamCooldownManager — DECLARES_METHOD → gui.battle_control.controllers.spam_protection.battle_spam_ctrl.SpamCooldownManager.isInProcess (Runtime class dictionary)
- gui.battle_control.controllers.spam_protection.battle_spam_ctrl.SpamCooldownManager — DECLARES_METHOD → gui.battle_control.controllers.spam_protection.battle_spam_ctrl.SpamCooldownManager.process (Runtime class dictionary)
- gui.battle_control.controllers.spam_protection.battle_spam_ctrl.SpamCooldownManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.spam_protection.battle_spam_ctrl.SpamEvents — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.battle_control.controllers.spam_protection.battle_spam_ctrl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:35Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 21 relationships.
