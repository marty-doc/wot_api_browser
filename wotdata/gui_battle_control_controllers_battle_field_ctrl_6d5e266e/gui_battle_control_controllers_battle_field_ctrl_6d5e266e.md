# gui.battle_control.controllers.battle_field_ctrl runtime API

- Module: gui.battle_control.controllers.battle_field_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:04Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.battle_field_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattleFieldCtrl", 
    "BigWorld", 
    "Event", 
    "IBattleFieldController", 
    "IBattleFieldListener", 
    "INVALIDATE_OP", 
    "IVehiclesAndPositionsController", 
    "VehicleSpottedStatus", 
    "ViewComponentsController", 
    "_SCOPE", 
    "_logger", 
    "absolute_import", 
    "g_playerEvents", 
    "logging", 
    "typing", 
    "viewitems", 
    "vos_collections"
  ]
}

### gui.battle_control.controllers.battle_field_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_BattleFieldCtrl__changeMaxVehicleHealth", 
    "_BattleFieldCtrl__changeVehicleHealth", 
    "_BattleFieldCtrl__clear", 
    "_BattleFieldCtrl__initializeVehiclesInfo", 
    "_BattleFieldCtrl__onTeamChanged", 
    "_BattleFieldCtrl__registerAliveVehicle", 
    "_BattleFieldCtrl__registerDeadVehicle", 
    "_BattleFieldCtrl__setAllyHealth", 
    "_BattleFieldCtrl__setAllyMaxHealth", 
    "_BattleFieldCtrl__setEnemyHealth", 
    "_BattleFieldCtrl__setEnemyMaxHealth", 
    "_BattleFieldCtrl__updateDeadVehicles", 
    "_BattleFieldCtrl__updateSpottedStatus", 
    "_BattleFieldCtrl__updateVehicleHealth", 
    "_BattleFieldCtrl__updateVehiclesHealth", 
    "addVehicleInfo", 
    "getAliveVehicles", 
    "getControllerID", 
    "getCtrlScope", 
    "getVehicleHealthInfo", 
    "invalidateArenaInfo", 
    "invalidateVehicleStatus", 
    "setVehicleHealth", 
    "setVehicleVisible", 
    "setViewComponents", 
    "startControl", 
    "stopControl", 
    "stopVehicleVisual", 
    "updatePositions", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IBattleFieldController", 
    "gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__changeMaxVehicleHealth

- Kind: method
- Signature: (self, vehicleID, newMaxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newMaxHealth"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__changeVehicleHealth

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newHealth", 
      "needUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__initializeVehiclesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__onTeamChanged

- Kind: method
- Signature: (self, teamID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teamID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__registerAliveVehicle

- Kind: method
- Signature: (self, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vInfoVO", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__registerDeadVehicle

- Kind: method
- Signature: (self, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vInfoVO", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__setAllyHealth

- Kind: method
- Signature: (self, vehicleID, currentHealth, newHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "currentHealth", 
      "newHealth"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__setAllyMaxHealth

- Kind: method
- Signature: (self, vehicleID, currentMaxHealth, newMaxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "currentMaxHealth", 
      "newMaxHealth"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__setEnemyHealth

- Kind: method
- Signature: (self, vehicleID, currentHealth, newHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "currentHealth", 
      "newHealth"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__setEnemyMaxHealth

- Kind: method
- Signature: (self, vehicleID, currentMaxHealth, newMaxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "currentMaxHealth", 
      "newMaxHealth"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__updateDeadVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__updateSpottedStatus

- Kind: method
- Signature: (self, vehicleID, vehicleSpottedStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "vehicleSpottedStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__updateVehicleHealth

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__updateVehiclesHealth

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vo", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.getAliveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.getVehicleHealthInfo

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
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
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.setVehicleHealth

- Kind: method
- Signature: (self, vehicleID, newHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newHealth"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.setVehicleVisible

- Kind: method
- Signature: (self, vehicleID, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "health"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.updatePositions

- Kind: method
- Signature: (self, iterator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getAliveVehicles", 
    "setVehicleData", 
    "setVehicleHealth", 
    "setVehicleVisible", 
    "stopVehicleVisual"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController.getAliveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController.setVehicleData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController.setVehicleHealth

- Kind: method
- Signature: (self, vehicleID, newHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newHealth"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController.setVehicleVisible

- Kind: method
- Signature: (self, vehicleID, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "health"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "updateDeadVehicles", 
    "updateTeamHealth", 
    "updateVehicleHealth"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener.updateDeadVehicles

- Kind: method
- Signature: (self, aliveAllies, deadAllies, aliveEnemies, deadEnemies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "aliveAllies", 
      "deadAllies", 
      "aliveEnemies", 
      "deadEnemies"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener.updateTeamHealth

- Kind: method
- Signature: (self, alliesHP, enemiesHP, totalAlliesHP, totalEnemiesHP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "alliesHP", 
      "enemiesHP", 
      "totalAlliesHP", 
      "totalEnemiesHP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener.updateVehicleHealth

- Kind: method
- Signature: (self, vehicleID, newHealth, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newHealth", 
      "maxHealth"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.INVALIDATE_OP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "INVITATION_DELIVERY_STATUS", 
    "NONE", 
    "PLAYER_STATUS", 
    "PREBATTLE_CHANGED", 
    "SORTING", 
    "VEHICLE_INFO", 
    "VEHICLE_ISTATS", 
    "VEHICLE_STATS", 
    "VEHICLE_STATUS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.battle_control.controllers.battle_field_ctrl.IVehiclesAndPositionsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getCtrlScope", 
    "updatePositions"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.battle_control.controllers.battle_field_ctrl.IVehiclesAndPositionsController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.IVehiclesAndPositionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.IVehiclesAndPositionsController.updatePositions

- Kind: method
- Signature: (self, iterator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.IVehiclesAndPositionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.VehicleSpottedStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DEFAULT", 
    "SPOTTED", 
    "UNSPOTTED"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.battle_control.controllers.battle_field_ctrl.ViewComponentsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_viewComponents", 
    "clearViewComponents", 
    "setViewComponents"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

### gui.battle_control.controllers.battle_field_ctrl.ViewComponentsController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.ViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl.ViewComponentsController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_field_ctrl.ViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_field_ctrl._SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CONTACTS", 
    "INVITATIONS", 
    "LOAD", 
    "OVERRIDE_SETTINGS", 
    "PERIOD", 
    "POSITIONS", 
    "TEAMS_BASES", 
    "VEHICLES", 
    "VIEW_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.battle_field_ctrl._logger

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

### gui.battle_control.controllers.battle_field_ctrl.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.battle_control.controllers.battle_field_ctrl.viewitems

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
    "first_line": 272, 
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

- gui.battle_control.controllers.battle_field_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__changeMaxVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__changeVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__clear (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__initializeVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__onTeamChanged (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__registerAliveVehicle (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__registerDeadVehicle (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__setAllyHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__setAllyMaxHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__setEnemyHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__setEnemyMaxHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__updateDeadVehicles (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__updateSpottedStatus (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__updateVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl._BattleFieldCtrl__updateVehiclesHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.getAliveVehicles (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.getVehicleHealthInfo (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.invalidateArenaInfo (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.invalidateVehicleStatus (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.setVehicleVisible (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.startControl (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.updatePositions (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl.updateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — INHERITS → gui.battle_control.arena_info.interfaces.IBattleFieldController (Runtime class __bases__)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — INHERITS → gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController (Runtime class __bases__)
- gui.battle_control.controllers.battle_field_ctrl.BattleFieldCtrl — INHERITS → gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController.getAliveVehicles (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController.setVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController.setVehicleVisible (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.IBattleFieldController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener.updateDeadVehicles (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener.updateTeamHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener.updateVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_field_ctrl.INVALIDATE_OP — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.controllers.battle_field_ctrl.IVehiclesAndPositionsController — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.IVehiclesAndPositionsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.IVehiclesAndPositionsController — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.IVehiclesAndPositionsController.updatePositions (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.IVehiclesAndPositionsController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.controllers.battle_field_ctrl.VehicleSpottedStatus — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.controllers.battle_field_ctrl.ViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.ViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.battle_field_ctrl.ViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.battle_field_ctrl.ViewComponentsController — INHERITS → gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.battle_field_ctrl._SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_field_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.battle_field_ctrl — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.battle_control.controllers.battle_field_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.battle_field_ctrl — IMPORTS → Event (Runtime module namespace reference)
- gui.battle_control.controllers.battle_field_ctrl — IMPORTS → gui.battle_control.arena_info.vos_collections (Runtime module namespace reference)
- gui.battle_control.controllers.battle_field_ctrl — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_control.controllers.battle_field_ctrl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:04Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 60 relationships.
