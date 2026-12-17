# gui.prb_control.entities.base.limits runtime API

- Module: gui.prb_control.entities.base.limits
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:51Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.limits

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "AbstractTeamIsValid", 
    "ITeamLimit", 
    "IVehicleLimit", 
    "LimitsCollection", 
    "MaxCount", 
    "PREBATTLE_ACCOUNT_STATE", 
    "PREBATTLE_RESTRICTION", 
    "PREBATTLE_ROSTER", 
    "TeamAllPlayersReady", 
    "TeamIsValid", 
    "TeamNoPlayersInBattle", 
    "TotalMaxCount", 
    "VEHICLE_CLASS_TAGS", 
    "ValidationResult", 
    "VehicleIsValid", 
    "VehiclesLevelLimit", 
    "defaultdict", 
    "findFirst", 
    "g_currentVehicle", 
    "getVehicleType", 
    "isTeamValid", 
    "isVehicleValid", 
    "prb_getters", 
    "typing", 
    "weakref"
  ]
}

### gui.prb_control.entities.base.limits.AbstractTeamIsValid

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

### gui.prb_control.entities.base.limits.AbstractTeamIsValid._getAccountsInfo

- Kind: method
- Signature: (self, rosters, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.AbstractTeamIsValid", 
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

### gui.prb_control.entities.base.limits.ITeamLimit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.limits.ITeamLimit.check

- Kind: method
- Signature: (self, rosters, team, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.ITeamLimit", 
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
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.limits.IVehicleLimit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.limits.IVehicleLimit.check

- Kind: method
- Signature: (self, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.IVehicleLimit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teamLimits"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.limits.LimitsCollection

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

### gui.prb_control.entities.base.limits.LimitsCollection._getEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.LimitsCollection", 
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

### gui.prb_control.entities.base.limits.LimitsCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.LimitsCollection", 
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

### gui.prb_control.entities.base.limits.LimitsCollection.isMaxCountValid

- Kind: method
- Signature: (self, team, assigned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.LimitsCollection", 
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

### gui.prb_control.entities.base.limits.LimitsCollection.isTeamValid

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.LimitsCollection", 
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

### gui.prb_control.entities.base.limits.LimitsCollection.isTeamsValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.LimitsCollection", 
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

### gui.prb_control.entities.base.limits.LimitsCollection.isVehicleValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.LimitsCollection", 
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

### gui.prb_control.entities.base.limits.MaxCount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.ITeamLimit"
  ]
}

### gui.prb_control.entities.base.limits.MaxCount.check

- Kind: method
- Signature: (self, rosters, team, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.MaxCount", 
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
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.limits.PREBATTLE_ACCOUNT_STATE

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

### gui.prb_control.entities.base.limits.PREBATTLE_RESTRICTION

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

### gui.prb_control.entities.base.limits.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.PREBATTLE_RESTRICTION", 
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

### gui.prb_control.entities.base.limits.PREBATTLE_RESTRICTION.getVehClassTags

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.PREBATTLE_RESTRICTION", 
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

### gui.prb_control.entities.base.limits.PREBATTLE_RESTRICTION.inVehClassLimit

- Kind: method
- Signature: (cls, search)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.PREBATTLE_RESTRICTION", 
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

### gui.prb_control.entities.base.limits.PREBATTLE_ROSTER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "ASSIGNED", 
    "ASSIGNED_IN_TEAM1", 
    "ASSIGNED_IN_TEAM2", 
    "PREBATTLE_RANGES", 
    "UNASSIGNED", 
    "UNASSIGNED_IN_TEAM1", 
    "UNASSIGNED_IN_TEAM2", 
    "UNKNOWN", 
    "getRange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.limits.PREBATTLE_ROSTER.getRange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.PREBATTLE_ROSTER", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "pbType", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.limits.TeamAllPlayersReady

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_TeamAllPlayersReady__isPlayerNotReady", 
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.AbstractTeamIsValid"
  ]
}

### gui.prb_control.entities.base.limits.TeamAllPlayersReady._TeamAllPlayersReady__isPlayerNotReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.TeamAllPlayersReady", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.limits.TeamAllPlayersReady.check

- Kind: method
- Signature: (self, rosters, team, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.TeamAllPlayersReady", 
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
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.limits.TeamIsValid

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

### gui.prb_control.entities.base.limits.TeamIsValid.check

- Kind: method
- Signature: (self, rosters, team, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.TeamIsValid", 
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

### gui.prb_control.entities.base.limits.TeamNoPlayersInBattle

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

### gui.prb_control.entities.base.limits.TeamNoPlayersInBattle._TeamNoPlayersInBattle__isPlayerInBattle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.TeamNoPlayersInBattle", 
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

### gui.prb_control.entities.base.limits.TeamNoPlayersInBattle.check

- Kind: method
- Signature: (self, rosters, team, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.TeamNoPlayersInBattle", 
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

### gui.prb_control.entities.base.limits.TotalMaxCount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.ITeamLimit"
  ]
}

### gui.prb_control.entities.base.limits.TotalMaxCount.check

- Kind: method
- Signature: (self, rosters, team, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.TotalMaxCount", 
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
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.limits.ValidationResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ValidationResult(isValid, restriction, ctx)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "isValid", 
    "restriction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.prb_control.entities.base.limits.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.ValidationResult", 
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

### gui.prb_control.entities.base.limits.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.ValidationResult", 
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

### gui.prb_control.entities.base.limits.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.ValidationResult", 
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

### gui.prb_control.entities.base.limits.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.limits.ValidationResult"
}

### gui.prb_control.entities.base.limits.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.limits.ValidationResult"
}

### gui.prb_control.entities.base.limits.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.limits.ValidationResult"
}

### gui.prb_control.entities.base.limits.VehicleIsValid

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

### gui.prb_control.entities.base.limits.VehicleIsValid.check

- Kind: method
- Signature: (self, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.VehicleIsValid", 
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

### gui.prb_control.entities.base.limits.VehiclesLevelLimit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_VehiclesLevelLimit__calculate", 
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.ITeamLimit"
  ]
}

### gui.prb_control.entities.base.limits.VehiclesLevelLimit._VehiclesLevelLimit__calculate

- Kind: method
- Signature: (self, rosters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.VehiclesLevelLimit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rosters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.limits.VehiclesLevelLimit.check

- Kind: method
- Signature: (self, rosters, team, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.limits.VehiclesLevelLimit", 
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
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.limits.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.prb_control.entities.base.limits.findFirst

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

### gui.prb_control.entities.base.limits.g_currentVehicle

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

### gui.prb_control.entities.base.limits.getVehicleType

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.limits.isTeamValid

- Kind: function
- Signature: (accountsInfo, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "accountsInfo", 
      "limits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/prebattle_shared.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.limits.isVehicleValid

- Kind: function
- Signature: (vehDescr, vehAmmo, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehDescr", 
      "vehAmmo", 
      "limits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/prebattle_shared.py", 
    "first_line": 53, 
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

- gui.prb_control.entities.base.limits.AbstractTeamIsValid — DECLARES_METHOD → gui.prb_control.entities.base.limits.AbstractTeamIsValid._getAccountsInfo (Runtime class dictionary)
- gui.prb_control.entities.base.limits.AbstractTeamIsValid — INHERITS → gui.prb_control.entities.base.limits.ITeamLimit (Runtime class __bases__)
- gui.prb_control.entities.base.limits.ITeamLimit — DECLARES_METHOD → gui.prb_control.entities.base.limits.ITeamLimit.check (Runtime class dictionary)
- gui.prb_control.entities.base.limits.ITeamLimit — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.limits.IVehicleLimit — DECLARES_METHOD → gui.prb_control.entities.base.limits.IVehicleLimit.check (Runtime class dictionary)
- gui.prb_control.entities.base.limits.IVehicleLimit — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.limits.LimitsCollection — DECLARES_METHOD → gui.prb_control.entities.base.limits.LimitsCollection._getEntity (Runtime class dictionary)
- gui.prb_control.entities.base.limits.LimitsCollection — DECLARES_METHOD → gui.prb_control.entities.base.limits.LimitsCollection.clear (Runtime class dictionary)
- gui.prb_control.entities.base.limits.LimitsCollection — DECLARES_METHOD → gui.prb_control.entities.base.limits.LimitsCollection.isMaxCountValid (Runtime class dictionary)
- gui.prb_control.entities.base.limits.LimitsCollection — DECLARES_METHOD → gui.prb_control.entities.base.limits.LimitsCollection.isTeamValid (Runtime class dictionary)
- gui.prb_control.entities.base.limits.LimitsCollection — DECLARES_METHOD → gui.prb_control.entities.base.limits.LimitsCollection.isTeamsValid (Runtime class dictionary)
- gui.prb_control.entities.base.limits.LimitsCollection — DECLARES_METHOD → gui.prb_control.entities.base.limits.LimitsCollection.isVehicleValid (Runtime class dictionary)
- gui.prb_control.entities.base.limits.LimitsCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.limits.MaxCount — DECLARES_METHOD → gui.prb_control.entities.base.limits.MaxCount.check (Runtime class dictionary)
- gui.prb_control.entities.base.limits.MaxCount — INHERITS → gui.prb_control.entities.base.limits.ITeamLimit (Runtime class __bases__)
- gui.prb_control.entities.base.limits.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.prb_control.entities.base.limits.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- gui.prb_control.entities.base.limits.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.prb_control.entities.base.limits.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- gui.prb_control.entities.base.limits.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.prb_control.entities.base.limits.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- gui.prb_control.entities.base.limits.PREBATTLE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.limits.PREBATTLE_ROSTER — DECLARES_METHOD → gui.prb_control.entities.base.limits.PREBATTLE_ROSTER.getRange (Runtime class dictionary)
- gui.prb_control.entities.base.limits.PREBATTLE_ROSTER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.limits.TeamAllPlayersReady — DECLARES_METHOD → gui.prb_control.entities.base.limits.TeamAllPlayersReady._TeamAllPlayersReady__isPlayerNotReady (Runtime class dictionary)
- gui.prb_control.entities.base.limits.TeamAllPlayersReady — DECLARES_METHOD → gui.prb_control.entities.base.limits.TeamAllPlayersReady.check (Runtime class dictionary)
- gui.prb_control.entities.base.limits.TeamAllPlayersReady — INHERITS → gui.prb_control.entities.base.limits.AbstractTeamIsValid (Runtime class __bases__)
- gui.prb_control.entities.base.limits.TeamIsValid — DECLARES_METHOD → gui.prb_control.entities.base.limits.TeamIsValid.check (Runtime class dictionary)
- gui.prb_control.entities.base.limits.TeamIsValid — INHERITS → gui.prb_control.entities.base.limits.AbstractTeamIsValid (Runtime class __bases__)
- gui.prb_control.entities.base.limits.TeamNoPlayersInBattle — DECLARES_METHOD → gui.prb_control.entities.base.limits.TeamNoPlayersInBattle._TeamNoPlayersInBattle__isPlayerInBattle (Runtime class dictionary)
- gui.prb_control.entities.base.limits.TeamNoPlayersInBattle — DECLARES_METHOD → gui.prb_control.entities.base.limits.TeamNoPlayersInBattle.check (Runtime class dictionary)
- gui.prb_control.entities.base.limits.TeamNoPlayersInBattle — INHERITS → gui.prb_control.entities.base.limits.ITeamLimit (Runtime class __bases__)
- gui.prb_control.entities.base.limits.TotalMaxCount — DECLARES_METHOD → gui.prb_control.entities.base.limits.TotalMaxCount.check (Runtime class dictionary)
- gui.prb_control.entities.base.limits.TotalMaxCount — INHERITS → gui.prb_control.entities.base.limits.ITeamLimit (Runtime class __bases__)
- gui.prb_control.entities.base.limits.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.base.limits.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.base.limits.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.base.limits.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.base.limits.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.base.limits.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.base.limits.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.base.limits.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.base.limits.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.base.limits.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.base.limits.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.base.limits.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.base.limits.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.base.limits.VehicleIsValid — DECLARES_METHOD → gui.prb_control.entities.base.limits.VehicleIsValid.check (Runtime class dictionary)
- gui.prb_control.entities.base.limits.VehicleIsValid — INHERITS → gui.prb_control.entities.base.limits.IVehicleLimit (Runtime class __bases__)
- gui.prb_control.entities.base.limits.VehiclesLevelLimit — DECLARES_METHOD → gui.prb_control.entities.base.limits.VehiclesLevelLimit._VehiclesLevelLimit__calculate (Runtime class dictionary)
- gui.prb_control.entities.base.limits.VehiclesLevelLimit — DECLARES_METHOD → gui.prb_control.entities.base.limits.VehiclesLevelLimit.check (Runtime class dictionary)
- gui.prb_control.entities.base.limits.VehiclesLevelLimit — INHERITS → gui.prb_control.entities.base.limits.ITeamLimit (Runtime class __bases__)
- gui.prb_control.entities.base.limits.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.prb_control.entities.base.limits — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.base.limits — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.entities.base.limits — IMPORTS → typing (Runtime module namespace reference)
- gui.prb_control.entities.base.limits — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:51Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 48 relationships.
