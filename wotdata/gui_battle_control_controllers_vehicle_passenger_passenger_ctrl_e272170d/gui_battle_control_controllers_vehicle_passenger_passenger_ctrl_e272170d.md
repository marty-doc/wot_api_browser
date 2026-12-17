# gui.battle_control.controllers.vehicle_passenger.passenger_ctrl runtime API

- Module: gui.battle_control.controllers.vehicle_passenger.passenger_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:38Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "Event", 
    "IVehiclePassengerController", 
    "ReprInjector", 
    "UNKNOWN_VEHICLE_ID", 
    "VEHICLE_VIEW_STATE", 
    "VehiclePassengerController", 
    "absolute_import", 
    "avatar_getter", 
    "typing", 
    "weakref"
  ]
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "currentVehicleID", 
    "isCurrentPlayerVehicle", 
    "isCurrentVehicleAlive", 
    "isCurrentVehicleFPV", 
    "onVehiclePassengerUpdate", 
    "onVehiclePassengerUpdating", 
    "playerVehicleID", 
    "setPlayerVehicle"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController.currentVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController.isCurrentPlayerVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController.isCurrentVehicleAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController.isCurrentVehicleFPV

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController.playerVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController.setPlayerVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_interfaces.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.UNKNOWN_VEHICLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_VehiclePassengerController__eManager", 
    "_VehiclePassengerController__isCurrentVehicleAlive", 
    "_VehiclePassengerController__isCurrentVehicleFPV", 
    "_VehiclePassengerController__latePassengerUpdate", 
    "_VehiclePassengerController__onVehicleStateUpdated", 
    "_VehiclePassengerController__playerVehicleID", 
    "_VehiclePassengerController__updateCurrentVehicleInfo", 
    "_VehiclePassengerController__updateVehiclePassengerInfo", 
    "_VehiclePassengerController__vehStateCtrl", 
    "_getCurrentVehicle", 
    "currentVehicleID", 
    "getControllerID", 
    "isCurrentPlayerVehicle", 
    "isCurrentVehicleAlive", 
    "isCurrentVehicleFPV", 
    "onVehiclePassengerUpdate", 
    "onVehiclePassengerUpdating", 
    "playerVehicleID", 
    "setPlayerVehicle", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController"
  ]
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController._VehiclePassengerController__latePassengerUpdate

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_ctrl.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController._VehiclePassengerController__onVehicleStateUpdated

- Kind: method
- Signature: (self, stateID, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_ctrl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController._VehiclePassengerController__updateCurrentVehicleInfo

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_ctrl.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController._VehiclePassengerController__updateVehiclePassengerInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController", 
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
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_ctrl.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController._getCurrentVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_ctrl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController.currentVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_ctrl.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController.isCurrentPlayerVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController.isCurrentVehicleAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController.isCurrentVehicleFPV

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController.playerVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController.setPlayerVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_ctrl.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_ctrl.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_ctrl.py", 
    "first_line": 85, 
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

- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController.currentVehicleID (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController.isCurrentPlayerVehicle (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController.isCurrentVehicleAlive (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController.isCurrentVehicleFPV (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController.playerVehicleID (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.IVehiclePassengerController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.ReprInjector — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.ReprInjector.simple (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.ReprInjector — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.ReprInjector.withParent (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController._VehiclePassengerController__latePassengerUpdate (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController._VehiclePassengerController__onVehicleStateUpdated (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController._VehiclePassengerController__updateCurrentVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController._VehiclePassengerController__updateVehiclePassengerInfo (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController._getCurrentVehicle (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController.currentVehicleID (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController.isCurrentPlayerVehicle (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController.isCurrentVehicleAlive (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController.isCurrentVehicleFPV (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController.playerVehicleID (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl.VehiclePassengerController — INHERITS → gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl — IMPORTS → Event (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl — IMPORTS → typing (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_passenger.passenger_ctrl — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:38Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 31 relationships.
