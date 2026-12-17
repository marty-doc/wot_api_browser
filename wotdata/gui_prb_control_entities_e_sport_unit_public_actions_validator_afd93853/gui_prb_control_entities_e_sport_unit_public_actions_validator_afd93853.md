# gui.prb_control.entities.e_sport.unit.public.actions_validator runtime API

- Module: gui.prb_control.entities.e_sport.unit.public.actions_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:15Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.e_sport.unit.public.actions_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "CommanderValidator", 
    "ESportActionsValidator", 
    "ESportLevelsValidator", 
    "ESportSearchValidator", 
    "UNIT_RESTRICTION", 
    "UnitActionsValidator", 
    "UnitLevelsValidator", 
    "ValidationResult"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.actions_validator.ActionsValidatorComposite

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_validate", 
    "addValidator", 
    "addWarning", 
    "removeValidator", 
    "removeWarning"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.actions_validator.ActionsValidatorComposite._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.actions_validator.ActionsValidatorComposite.addValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "validator"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.actions_validator.ActionsValidatorComposite.addWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "warning"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.actions_validator.ActionsValidatorComposite.removeValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "validator"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.actions_validator.ActionsValidatorComposite.removeWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "warning"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.actions_validator.CommanderValidator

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

### gui.prb_control.entities.e_sport.unit.public.actions_validator.CommanderValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.CommanderValidator", 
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

### gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_createLevelsValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportActionsValidator._createLevelsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/actions_validator.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportLevelsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getInvalidLevels", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.CommanderValidator"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportLevelsValidator._getInvalidLevels

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportLevelsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/actions_validator.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportLevelsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportLevelsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/actions_validator.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportSearchValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_isEnabled", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitLevelsValidator"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportSearchValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportSearchValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/actions_validator.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportSearchValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportSearchValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/actions_validator.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.actions_validator.UNIT_RESTRICTION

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

### gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator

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

### gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator._createLevelsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator", 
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

### gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator._createPlayerValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator", 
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

### gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator", 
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

### gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator", 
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

### gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator", 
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

### gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator.getLevelsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator", 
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

### gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator.getPlayerValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator", 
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

### gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator.getSlotsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator", 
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

### gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator.getStateValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator", 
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

### gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator.getVehiclesValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator", 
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

### gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator.validateStateToStartBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator", 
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

### gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitLevelsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_areVehiclesSelected", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitLevelsValidator._areVehiclesSelected

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitLevelsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitLevelsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitLevelsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult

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

### gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult", 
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

### gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult", 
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

### gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult", 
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

### gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult"
}

### gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult"
}

### gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.e_sport.unit.public.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.ActionsValidatorComposite — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.CommanderValidator — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.CommanderValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.CommanderValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportActionsValidator — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportActionsValidator._createLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportActionsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportLevelsValidator — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportLevelsValidator._getInvalidLevels (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportLevelsValidator — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportLevelsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportLevelsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportSearchValidator — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportSearchValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportSearchValidator — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportSearchValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.ESportSearchValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitLevelsValidator (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.UNIT_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator._createLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator._createPlayerValidator (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator._createSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator.getLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator.getPlayerValidator (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator.getSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator.getStateValidator (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator.getVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator.validateStateToStartBattle (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitLevelsValidator — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitLevelsValidator._areVehiclesSelected (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitLevelsValidator — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitLevelsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.UnitLevelsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.e_sport.unit.public.actions_validator.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:15Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 39 relationships.
