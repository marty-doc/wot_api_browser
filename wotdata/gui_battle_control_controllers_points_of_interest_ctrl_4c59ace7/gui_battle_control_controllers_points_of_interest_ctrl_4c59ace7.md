# gui.battle_control.controllers.points_of_interest_ctrl runtime API

- Module: gui.battle_control.controllers.points_of_interest_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:24Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.points_of_interest_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "CGF", 
    "Event", 
    "IPointsOfInterestController", 
    "PoiStateUpdateSystem", 
    "PointsOfInterestController", 
    "_logger", 
    "absolute_import", 
    "findFirst", 
    "logging", 
    "typing"
  ]
}

### gui.battle_control.controllers.points_of_interest_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getPoiEntity", 
    "getPoiState", 
    "getVehicleCapturingPoiGO", 
    "onPoiCaptured", 
    "onPoiEquipmentUsed", 
    "onPoiInvaderDestroyed"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController.getPoiEntity

- Kind: method
- Signature: (poiID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "poiID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController.getPoiState

- Kind: method
- Signature: (poiID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "poiID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController.getVehicleCapturingPoiGO

- Kind: method
- Signature: (self, poiName, entityGameObject, vehicleID, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "poiName", 
      "entityGameObject", 
      "vehicleID", 
      "spaceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ListenersIterate", 
    "Reactions", 
    "StateAccess", 
    "StateIterate", 
    "getStateAccess", 
    "getStates", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem.getStateAccess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem.getStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getControllerID", 
    "getPoiEntity", 
    "getPoiState", 
    "getVehicleCapturingPoiGO", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IPointsOfInterestController"
  ]
}

### gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/points_of_interest_ctrl.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.getPoiEntity

- Kind: method
- Signature: (poiID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "poiID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/points_of_interest_ctrl.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.getPoiState

- Kind: method
- Signature: (poiID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "poiID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/points_of_interest_ctrl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.getVehicleCapturingPoiGO

- Kind: method
- Signature: (self, poiName, entityGameObject, vehicleID, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "poiName", 
      "entityGameObject", 
      "vehicleID", 
      "spaceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/points_of_interest_ctrl.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/points_of_interest_ctrl.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/points_of_interest_ctrl.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.points_of_interest_ctrl._logger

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

### gui.battle_control.controllers.points_of_interest_ctrl.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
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

- gui.battle_control.controllers.points_of_interest_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController — DECLARES_METHOD → gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController.getPoiEntity (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController — DECLARES_METHOD → gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController.getPoiState (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController — DECLARES_METHOD → gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController.getVehicleCapturingPoiGO (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl.IPointsOfInterestController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem — DECLARES_METHOD → gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem.getStateAccess (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem — DECLARES_METHOD → gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem.getStates (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem — DECLARES_METHOD → gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem.periodUpdate (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl.PoiStateUpdateSystem — INHERITS → CGF.System (Runtime class __bases__)
- gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController — DECLARES_METHOD → gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController — DECLARES_METHOD → gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.getPoiEntity (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController — DECLARES_METHOD → gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.getPoiState (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController — DECLARES_METHOD → gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.getVehicleCapturingPoiGO (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController — DECLARES_METHOD → gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController — DECLARES_METHOD → gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.points_of_interest_ctrl.PointsOfInterestController — INHERITS → gui.battle_control.arena_info.interfaces.IPointsOfInterestController (Runtime class __bases__)
- gui.battle_control.controllers.points_of_interest_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.points_of_interest_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.points_of_interest_ctrl — IMPORTS → CGF (Runtime module namespace reference)
- gui.battle_control.controllers.points_of_interest_ctrl — IMPORTS → Event (Runtime module namespace reference)
- gui.battle_control.controllers.points_of_interest_ctrl — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_control.controllers.points_of_interest_ctrl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:24Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 22 relationships.
