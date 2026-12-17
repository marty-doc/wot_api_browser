# gui.battle_control.controllers.view_points_ctrl runtime API

- Module: gui.battle_control.controllers.view_points_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:41Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.view_points_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AliveItemsCollection", 
    "AllyItemsCollection", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "IViewPointsController", 
    "LOG_DEBUG", 
    "RankedVehicleInfoSortKey", 
    "SpawnGroupVehicleInfoSortKey", 
    "SquadmanSpawnGroupVehicleInfoSortKey", 
    "SquadmanVehicleInfoSortKey", 
    "VehicleInfoSortKey", 
    "VehiclesItemsCollection", 
    "ViewPointsController", 
    "absolute_import", 
    "functools", 
    "weakref"
  ]
}

### gui.battle_control.controllers.view_points_ctrl.AliveItemsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_buildSeq", 
    "_collection"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection"
  ]
}

### gui.battle_control.controllers.view_points_ctrl.AliveItemsCollection._buildSeq

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.AliveItemsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.view_points_ctrl.AllyItemsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildSeq"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection"
  ]
}

### gui.battle_control.controllers.view_points_ctrl.AllyItemsCollection._buildSeq

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.AllyItemsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.view_points_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.view_points_ctrl.IViewPointsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getCtrlScope", 
    "updateAttachedVehicle", 
    "updateViewPoints"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

### gui.battle_control.controllers.view_points_ctrl.IViewPointsController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.IViewPointsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.view_points_ctrl.IViewPointsController.updateAttachedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.IViewPointsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.view_points_ctrl.IViewPointsController.updateViewPoints

- Kind: method
- Signature: (self, viewPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.IViewPointsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.view_points_ctrl.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.view_points_ctrl.RankedVehicleInfoSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey"
  ]
}

### gui.battle_control.controllers.view_points_ctrl.RankedVehicleInfoSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.RankedVehicleInfoSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.view_points_ctrl.SpawnGroupVehicleInfoSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey"
  ]
}

### gui.battle_control.controllers.view_points_ctrl.SpawnGroupVehicleInfoSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.SpawnGroupVehicleInfoSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.view_points_ctrl.SquadmanSpawnGroupVehicleInfoSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_cmp", 
    "prebattleID"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.SpawnGroupVehicleInfoSortKey"
  ]
}

### gui.battle_control.controllers.view_points_ctrl.SquadmanSpawnGroupVehicleInfoSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.SquadmanSpawnGroupVehicleInfoSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.view_points_ctrl.SquadmanVehicleInfoSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_cmp", 
    "prebattleID"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey"
  ]
}

### gui.battle_control.controllers.view_points_ctrl.SquadmanVehicleInfoSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.SquadmanVehicleInfoSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.view_points_ctrl.VehicleInfoSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_cmp", 
    "vInfoVO", 
    "vStatsVO"
  ], 
  "bases": [
    "gui.shared.sort_key.SortKey"
  ]
}

### gui.battle_control.controllers.view_points_ctrl.VehicleInfoSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.VehicleInfoSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.view_points_ctrl.VehiclesItemsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_buildSeq", 
    "_getID"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections._Collection"
  ]
}

### gui.battle_control.controllers.view_points_ctrl.VehiclesItemsCollection._buildSeq

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.VehiclesItemsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.view_points_ctrl.VehiclesItemsCollection._getID

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.VehiclesItemsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewPointsController__arenaDP", 
    "_ViewPointsController__currentVehicleID", 
    "_ViewPointsController__currentViewPointID", 
    "_ViewPointsController__defineSortKeys", 
    "_ViewPointsController__doSelect", 
    "_ViewPointsController__doSwitch", 
    "_ViewPointsController__normalSortKey", 
    "_ViewPointsController__points", 
    "_ViewPointsController__squadManSortKey", 
    "getControllerID", 
    "selectVehicle", 
    "selectViewPoint", 
    "startControl", 
    "stopControl", 
    "switch", 
    "unselectVehicle", 
    "updateAttachedVehicle", 
    "updateViewPoints"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IViewPointsController"
  ]
}

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController._ViewPointsController__defineSortKeys

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/view_points_ctrl.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController._ViewPointsController__doSelect

- Kind: method
- Signature: (self, isViewpoint, vehOrPointId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isViewpoint", 
      "vehOrPointId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/view_points_ctrl.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController._ViewPointsController__doSwitch

- Kind: method
- Signature: (self, switchToNext, items, currentItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "switchToNext", 
      "items", 
      "currentItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/view_points_ctrl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/view_points_ctrl.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController.selectVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/view_points_ctrl.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController.selectViewPoint

- Kind: method
- Signature: (self, pointID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pointID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/view_points_ctrl.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/view_points_ctrl.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/view_points_ctrl.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController.switch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isNext"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/view_points_ctrl.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController.unselectVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/view_points_ctrl.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController.updateAttachedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/view_points_ctrl.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController.updateViewPoints

- Kind: method
- Signature: (self, viewPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/view_points_ctrl.py", 
    "first_line": 46, 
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

- gui.battle_control.controllers.view_points_ctrl.AliveItemsCollection — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.AliveItemsCollection._buildSeq (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.AliveItemsCollection — INHERITS → gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection (Runtime class __bases__)
- gui.battle_control.controllers.view_points_ctrl.AllyItemsCollection — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.AllyItemsCollection._buildSeq (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.AllyItemsCollection — INHERITS → gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection (Runtime class __bases__)
- gui.battle_control.controllers.view_points_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.view_points_ctrl.IViewPointsController — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.IViewPointsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.IViewPointsController — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.IViewPointsController.updateAttachedVehicle (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.IViewPointsController — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.IViewPointsController.updateViewPoints (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.IViewPointsController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.controllers.view_points_ctrl.RankedVehicleInfoSortKey — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.RankedVehicleInfoSortKey._cmp (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.RankedVehicleInfoSortKey — INHERITS → gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.controllers.view_points_ctrl.SpawnGroupVehicleInfoSortKey — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.SpawnGroupVehicleInfoSortKey._cmp (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.SpawnGroupVehicleInfoSortKey — INHERITS → gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.controllers.view_points_ctrl.SquadmanSpawnGroupVehicleInfoSortKey — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.SquadmanSpawnGroupVehicleInfoSortKey._cmp (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.SquadmanSpawnGroupVehicleInfoSortKey — INHERITS → gui.battle_control.arena_info.vos_collections.SpawnGroupVehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.controllers.view_points_ctrl.SquadmanVehicleInfoSortKey — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.SquadmanVehicleInfoSortKey._cmp (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.SquadmanVehicleInfoSortKey — INHERITS → gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.controllers.view_points_ctrl.VehicleInfoSortKey — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.VehicleInfoSortKey._cmp (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.VehicleInfoSortKey — INHERITS → gui.shared.sort_key.SortKey (Runtime class __bases__)
- gui.battle_control.controllers.view_points_ctrl.VehiclesItemsCollection — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.VehiclesItemsCollection._buildSeq (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.VehiclesItemsCollection — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.VehiclesItemsCollection._getID (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.VehiclesItemsCollection — INHERITS → gui.battle_control.arena_info.vos_collections._Collection (Runtime class __bases__)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.ViewPointsController._ViewPointsController__defineSortKeys (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.ViewPointsController._ViewPointsController__doSelect (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.ViewPointsController._ViewPointsController__doSwitch (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.ViewPointsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.ViewPointsController.selectVehicle (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.ViewPointsController.selectViewPoint (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.ViewPointsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.ViewPointsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.ViewPointsController.switch (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.ViewPointsController.unselectVehicle (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.ViewPointsController.updateAttachedVehicle (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController — DECLARES_METHOD → gui.battle_control.controllers.view_points_ctrl.ViewPointsController.updateViewPoints (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController — INHERITS → gui.battle_control.arena_info.interfaces.IViewPointsController (Runtime class __bases__)
- gui.battle_control.controllers.view_points_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.view_points_ctrl — IMPORTS → functools (Runtime module namespace reference)
- gui.battle_control.controllers.view_points_ctrl — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:41Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 38 relationships.
