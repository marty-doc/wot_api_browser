# frontline.gui.prb_control.entities.epic_battle_training.limits runtime API

- Module: frontline.gui.prb_control.entities.epic_battle_training.limits
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:39Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### frontline.gui.prb_control.entities.epic_battle_training.limits

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AbstractTeamIsValid", 
    "EpicBattleTrainingLimits", 
    "EpicVehicleIsValid", 
    "IItemsCache", 
    "LimitsCollection", 
    "ObserverInTeamIsValid", 
    "PREBATTLE_ACCOUNT_STATE", 
    "PREBATTLE_RESTRICTION", 
    "PREBATTLE_TYPE", 
    "TeamIsValid", 
    "TeamNoPlayersInBattle", 
    "VehicleIsValid", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "isVehLevelUnlockableInBattle", 
    "vehicles", 
    "viewvalues"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.AbstractTeamIsValid

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getAccountsInfo"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.ITeamLimit"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.AbstractTeamIsValid._getAccountsInfo

- Kind: method
- Signature: (self, rosters, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.AbstractTeamIsValid", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rosters", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.EpicBattleTrainingLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.limits.LimitsCollection"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.EpicVehicleIsValid

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.VehicleIsValid"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.EpicVehicleIsValid.check

- Kind: method
- Signature: (self, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.EpicVehicleIsValid", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teamLimits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/limits.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache"
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache"
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache"
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getEntity", 
    "clear", 
    "isMaxCountValid", 
    "isTeamValid", 
    "isTeamsValid", 
    "isVehicleValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection._getEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection.isMaxCountValid

- Kind: method
- Signature: (self, team, assigned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "team", 
      "assigned"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection.isTeamValid

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection.isTeamsValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection.isVehicleValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.ObserverInTeamIsValid

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ObserverInTeamIsValid__isAllObservers", 
    "check", 
    "itemsCache"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.AbstractTeamIsValid"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.ObserverInTeamIsValid._ObserverInTeamIsValid__isAllObservers

- Kind: method
- Signature: (cls, accountsInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.ObserverInTeamIsValid", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "accountsInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/limits.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.ObserverInTeamIsValid.check

- Kind: method
- Signature: (self, rosters, team, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.ObserverInTeamIsValid", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rosters", 
      "team", 
      "teamLimits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/limits.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.PREBATTLE_ACCOUNT_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AFK", 
    "IN_BATTLE", 
    "MAIN_STATE_MASK", 
    "NOT_READY", 
    "OFFLINE", 
    "READY", 
    "UNKNOWN"
  ], 
  "bases": []
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.PREBATTLE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "CREW_NOT_FULL", 
    "HAS_PLAYER_IN_BATTLE", 
    "LIMIT_AMMO", 
    "LIMIT_AT_SPG", 
    "LIMIT_CLASSES", 
    "LIMIT_CLASS_LEVEL", 
    "LIMIT_COMPONENTS", 
    "LIMIT_HEAVY_TANK", 
    "LIMIT_LEVEL", 
    "LIMIT_LIGHT_TANK", 
    "LIMIT_MAX_COUNT", 
    "LIMIT_MAX_OBSERVERS", 
    "LIMIT_MEDIUM_TANK", 
    "LIMIT_MIN_COUNT", 
    "LIMIT_NATIONS", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_SHELLS", 
    "LIMIT_SPG", 
    "LIMIT_TAGS", 
    "LIMIT_TOTAL_LEVEL", 
    "LIMIT_VEHICLES", 
    "PREVIEW_VEHICLE_IS_PRESENT", 
    "SERVER_LIMITS", 
    "TEAM_IS_IN_QUEUE", 
    "TUTORIAL_NOT_FINISHED", 
    "UNDEFINED", 
    "UNIT_NOT_FULL", 
    "UNSUITABLE_VEHICLE_FOR_BATTLE_ROYALE", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CLASS_LIMITS", 
    "VEHICLE_EPIC_ONLY", 
    "VEHICLE_GROUP_IS_NOT_READY", 
    "VEHICLE_GROUP_MIN", 
    "VEHICLE_GROUP_REQUIRED", 
    "VEHICLE_IGR_RENTALS_IS_OVER", 
    "VEHICLE_INVALID_STATES", 
    "VEHICLE_IN_BATTLE", 
    "VEHICLE_IN_PREMIUM_IGR_ONLY", 
    "VEHICLE_NOT_PRESENT", 
    "VEHICLE_NOT_READY", 
    "VEHICLE_NOT_SUPPORTED", 
    "VEHICLE_RENTALS_IS_OVER", 
    "VEHICLE_ROAMING", 
    "VEHICLE_ROTATION_GROUP_LOCKED", 
    "VEHICLE_TELECOM_RENTALS_IS_OVER", 
    "VEHICLE_WILL_BE_UNLOCKED", 
    "VEHICLE_WOT_PLUS_EXCLUSIVE_UNAVAILABLE", 
    "getVehClassRestrictions", 
    "getVehClassTags", 
    "inVehClassLimit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.PREBATTLE_RESTRICTION.getVehClassTags

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.PREBATTLE_RESTRICTION.inVehClassLimit

- Kind: method
- Signature: (cls, search)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "search"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.TeamIsValid

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.AbstractTeamIsValid"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.TeamIsValid.check

- Kind: method
- Signature: (self, rosters, team, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.TeamIsValid", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rosters", 
      "team", 
      "teamLimits"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.TeamNoPlayersInBattle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_TeamNoPlayersInBattle__isPlayerInBattle", 
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.ITeamLimit"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.TeamNoPlayersInBattle._TeamNoPlayersInBattle__isPlayerInBattle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.TeamNoPlayersInBattle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.TeamNoPlayersInBattle.check

- Kind: method
- Signature: (self, rosters, team, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.TeamNoPlayersInBattle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rosters", 
      "team", 
      "teamLimits"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.VehicleIsValid

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.IVehicleLimit"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.VehicleIsValid.check

- Kind: method
- Signature: (self, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.limits.VehicleIsValid", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teamLimits"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.isVehLevelUnlockableInBattle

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.limits.viewvalues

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

- frontline.gui.prb_control.entities.epic_battle_training.limits.AbstractTeamIsValid — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.limits.AbstractTeamIsValid._getAccountsInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.limits.AbstractTeamIsValid — INHERITS → gui.prb_control.entities.base.limits.ITeamLimit (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.limits.EpicBattleTrainingLimits — INHERITS → gui.prb_control.entities.base.limits.LimitsCollection (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.limits.EpicVehicleIsValid — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.limits.EpicVehicleIsValid.check (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.limits.EpicVehicleIsValid — INHERITS → gui.prb_control.entities.base.limits.VehicleIsValid (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache.fini (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache.init (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache.onDisconnected (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache.update (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache — DECLARES_PROPERTY → frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache — DECLARES_PROPERTY → frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache.items (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache — DECLARES_PROPERTY → frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache.waitForSync (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic_battle_training.limits.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection._getEntity (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection.clear (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection.isMaxCountValid (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection.isTeamValid (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection.isTeamsValid (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection.isVehicleValid (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.limits.LimitsCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.limits.ObserverInTeamIsValid — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.limits.ObserverInTeamIsValid._ObserverInTeamIsValid__isAllObservers (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.limits.ObserverInTeamIsValid — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.limits.ObserverInTeamIsValid.check (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.limits.ObserverInTeamIsValid — INHERITS → gui.prb_control.entities.base.limits.AbstractTeamIsValid (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.limits.PREBATTLE_RESTRICTION — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.limits.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.limits.PREBATTLE_RESTRICTION — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.limits.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.limits.PREBATTLE_RESTRICTION — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.limits.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.limits.PREBATTLE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.limits.TeamIsValid — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.limits.TeamIsValid.check (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.limits.TeamIsValid — INHERITS → gui.prb_control.entities.base.limits.AbstractTeamIsValid (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.limits.TeamNoPlayersInBattle — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.limits.TeamNoPlayersInBattle._TeamNoPlayersInBattle__isPlayerInBattle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.limits.TeamNoPlayersInBattle — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.limits.TeamNoPlayersInBattle.check (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.limits.TeamNoPlayersInBattle — INHERITS → gui.prb_control.entities.base.limits.ITeamLimit (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.limits.VehicleIsValid — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.limits.VehicleIsValid.check (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.limits.VehicleIsValid — INHERITS → gui.prb_control.entities.base.limits.IVehicleLimit (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.limits — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- frontline.gui.prb_control.entities.epic_battle_training.limits — IMPORTS → helpers.dependency (Runtime module namespace reference)
- frontline.gui.prb_control.entities.epic_battle_training.limits — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:39Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 37 relationships.
