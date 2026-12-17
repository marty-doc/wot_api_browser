# gui.prb_control.entities.stronghold.unit.actions_validator runtime API

- Module: gui.prb_control.entities.stronghold.unit.actions_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:42Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.stronghold.unit.actions_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_MODE_VEH_TAGS_EXCEPT_CLAN", 
    "CommanderValidator", 
    "StrongholdActionsValidator", 
    "StrongholdUnitPlayerValidator", 
    "StrongholdUnitSlotsValidator", 
    "StrongholdUnitStateValidator", 
    "StrongholdVehiclesValidator", 
    "UNIT_RESTRICTION", 
    "UnitActionsValidator", 
    "UnitPlayerValidator", 
    "UnitStateValidator", 
    "UnitVehiclesValidator", 
    "ValidationResult", 
    "prb_getters"
  ]
}

### gui.prb_control.entities.stronghold.unit.actions_validator.CommanderValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_isEnabled"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator"
  ]
}

### gui.prb_control.entities.stronghold.unit.actions_validator.CommanderValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.CommanderValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createPlayerValidator", 
    "_createSlotsValidator", 
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
  ]
}

### gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdActionsValidator._createPlayerValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/actions_validator.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/actions_validator.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/actions_validator.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/actions_validator.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdUnitPlayerValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitPlayerValidator"
  ]
}

### gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdUnitPlayerValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdUnitPlayerValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/actions_validator.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdUnitSlotsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.CommanderValidator"
  ]
}

### gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdUnitSlotsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdUnitSlotsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/actions_validator.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdUnitStateValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator"
  ]
}

### gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdUnitStateValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdUnitStateValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/actions_validator.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdVehiclesValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator"
  ]
}

### gui.prb_control.entities.stronghold.unit.actions_validator.UNIT_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "BAN_IS_SET", 
    "COMMANDER_VEHICLE_NOT_SELECTED", 
    "CURFEW", 
    "FORT_DISABLED", 
    "HAS_FROZEN_VEHICLES", 
    "INVALID_TOTAL_LEVEL", 
    "IS_IN_ARENA", 
    "IS_IN_IDLE", 
    "IS_IN_PRE_ARENA", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MAX_TOTAL_LEVEL", 
    "MIN_SLOTS", 
    "MIN_TOTAL_LEVEL", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "NEED_PLAYERS_SEARCH", 
    "NOT_IN_SLOT", 
    "NOT_READY_IN_SLOTS", 
    "PLAY_LIMITS_IS_ACTIVE", 
    "RANK_RESTRICTION", 
    "ROTATION_GROUP_LOCKED", 
    "UNDEFINED", 
    "UNIT_INACTIVE_PERIPHERY_BATTLE", 
    "UNIT_INACTIVE_PERIPHERY_SORTIE", 
    "UNIT_INACTIVE_PERIPHERY_UNDEF", 
    "UNIT_IS_FULL", 
    "UNIT_IS_IN_PLAYERS_MATCHING", 
    "UNIT_IS_LOCKED", 
    "UNIT_MAINTENANCE", 
    "UNIT_MIN_CLAN_MEMBERS", 
    "UNIT_NOT_FULL", 
    "UNIT_WAITINGFORDATA", 
    "UNIT_WILL_SEARCH_PLAYERS", 
    "UNIT_WRONG_DATA", 
    "UNSUITABLE_VEHICLE", 
    "VEHICLES_GROUP_IS_FULL", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CREW_NOT_FULL", 
    "VEHICLE_INVALID_LEVEL", 
    "VEHICLE_IS_IN_BATTLE", 
    "VEHICLE_LIMITS", 
    "VEHICLE_NOT_SELECTED", 
    "VEHICLE_NOT_VALID", 
    "VEHICLE_NOT_VALID_FOR_EVENT", 
    "VEHICLE_RENT_IS_OVER", 
    "VEHICLE_WRONG_MODE", 
    "XP_PENALTY_VEHICLE_LEVELS", 
    "ZERO_TOTAL_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_createLevelsValidator", 
    "_createPlayerValidator", 
    "_createSlotsValidator", 
    "_createStateValidator", 
    "_createVehiclesValidator", 
    "getLevelsValidator", 
    "getPlayerValidator", 
    "getSlotsValidator", 
    "getStateValidator", 
    "getVehiclesValidator", 
    "validateStateToStartBattle"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

### gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator._createLevelsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator._createPlayerValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator.getLevelsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator.getPlayerValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator.getSlotsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator.getStateValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator.getVehiclesValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator.validateStateToStartBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.UnitPlayerValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### gui.prb_control.entities.stronghold.unit.actions_validator.UnitPlayerValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.UnitPlayerValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.UnitStateValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### gui.prb_control.entities.stronghold.unit.actions_validator.UnitStateValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.UnitStateValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.UnitVehiclesValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_getVehiclesInfo", 
    "_isCheckForRent", 
    "_isValidMode", 
    "_isVehicleSuitableForMode", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### gui.prb_control.entities.stronghold.unit.actions_validator.UnitVehiclesValidator._getVehiclesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.UnitVehiclesValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.UnitVehiclesValidator._isCheckForRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.UnitVehiclesValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.UnitVehiclesValidator._isValidMode

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.UnitVehiclesValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.UnitVehiclesValidator._isVehicleSuitableForMode

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.UnitVehiclesValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.UnitVehiclesValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.UnitVehiclesValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult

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

### gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult", 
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

### gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult", 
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

### gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult", 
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

### gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult"
}

### gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult"
}

### gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.stronghold.unit.actions_validator.CommanderValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.CommanderValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.CommanderValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdActionsValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdActionsValidator._createPlayerValidator (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdActionsValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdActionsValidator._createSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdActionsValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdActionsValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdActionsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdUnitPlayerValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdUnitPlayerValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdUnitPlayerValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitPlayerValidator (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdUnitSlotsValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdUnitSlotsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdUnitSlotsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdUnitStateValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdUnitStateValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdUnitStateValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.actions_validator.StrongholdVehiclesValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.actions_validator.UNIT_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator._createLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator._createPlayerValidator (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator._createSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator.getLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator.getPlayerValidator (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator.getSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator.getStateValidator (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator.getVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator.validateStateToStartBattle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.UnitActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.actions_validator.UnitPlayerValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.UnitPlayerValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.UnitPlayerValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.actions_validator.UnitStateValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.UnitStateValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.UnitStateValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.actions_validator.UnitVehiclesValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.UnitVehiclesValidator._getVehiclesInfo (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.UnitVehiclesValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.UnitVehiclesValidator._isCheckForRent (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.UnitVehiclesValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.UnitVehiclesValidator._isValidMode (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.UnitVehiclesValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.UnitVehiclesValidator._isVehicleSuitableForMode (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.UnitVehiclesValidator — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.UnitVehiclesValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.UnitVehiclesValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.actions_validator.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.actions_validator — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:42Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 45 relationships.
