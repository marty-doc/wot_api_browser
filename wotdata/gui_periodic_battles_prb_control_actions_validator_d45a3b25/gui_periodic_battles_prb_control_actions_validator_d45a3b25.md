# gui.periodic_battles.prb_control.actions_validator runtime API

- Module: gui.periodic_battles.prb_control.actions_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:07Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.periodic_battles.prb_control.actions_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BaseActionsValidator", 
    "PRE_QUEUE_RESTRICTION", 
    "PrimeTimeStatus", 
    "PrimeTimeValidator", 
    "SquadPrimeTimeValidator", 
    "UNIT_RESTRICTION", 
    "UnitStateValidator", 
    "ValidationResult", 
    "_validateModeState"
  ]
}

### gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_isEnabled", 
    "_validate", 
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

### gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator.canPlayerDoAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ignoreEnable"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.actions_validator.PRE_QUEUE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BAN_IS_SET", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_NO_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MODE_IS_IN_PREANNOUNCE", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "MODE_SEASON_ENDED", 
    "QUALIFICATION_RESULTS_PROCESSING", 
    "UNDEFINED", 
    "VEHICLE_LIMITS", 
    "VEHICLE_WILL_BE_UNLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.periodic_battles.prb_control.actions_validator.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getController", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator._getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/actions_validator.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/actions_validator.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getController", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator"
  ]
}

### gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator._getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/actions_validator.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/actions_validator.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.periodic_battles.prb_control.actions_validator.UNIT_RESTRICTION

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

### gui.periodic_battles.prb_control.actions_validator.UnitStateValidator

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

### gui.periodic_battles.prb_control.actions_validator.UnitStateValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.UnitStateValidator", 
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

### gui.periodic_battles.prb_control.actions_validator.ValidationResult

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

### gui.periodic_battles.prb_control.actions_validator.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.ValidationResult", 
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

### gui.periodic_battles.prb_control.actions_validator.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.ValidationResult", 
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

### gui.periodic_battles.prb_control.actions_validator.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.ValidationResult", 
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

### gui.periodic_battles.prb_control.actions_validator.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.ValidationResult"
}

### gui.periodic_battles.prb_control.actions_validator.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.ValidationResult"
}

### gui.periodic_battles.prb_control.actions_validator.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.ValidationResult"
}

### gui.periodic_battles.prb_control.actions_validator._validateModeState

- Kind: function
- Signature: (controller, restrictions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "controller", 
      "restrictions"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/actions_validator.py", 
    "first_line": 8, 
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

- gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator — DECLARES_METHOD → gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator — DECLARES_METHOD → gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator — DECLARES_METHOD → gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.periodic_battles.prb_control.actions_validator.PRE_QUEUE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.periodic_battles.prb_control.actions_validator.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator — DECLARES_METHOD → gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator._getController (Runtime class dictionary)
- gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator — DECLARES_METHOD → gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator._validate (Runtime class dictionary)
- gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator — DECLARES_METHOD → gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator._getController (Runtime class dictionary)
- gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator — DECLARES_METHOD → gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator._validate (Runtime class dictionary)
- gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator (Runtime class __bases__)
- gui.periodic_battles.prb_control.actions_validator.UNIT_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.periodic_battles.prb_control.actions_validator.UnitStateValidator — DECLARES_METHOD → gui.periodic_battles.prb_control.actions_validator.UnitStateValidator._validate (Runtime class dictionary)
- gui.periodic_battles.prb_control.actions_validator.UnitStateValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.periodic_battles.prb_control.actions_validator.ValidationResult — DECLARES_METHOD → gui.periodic_battles.prb_control.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- gui.periodic_battles.prb_control.actions_validator.ValidationResult — DECLARES_METHOD → gui.periodic_battles.prb_control.actions_validator.ValidationResult._make (Runtime class dictionary)
- gui.periodic_battles.prb_control.actions_validator.ValidationResult — DECLARES_METHOD → gui.periodic_battles.prb_control.actions_validator.ValidationResult._replace (Runtime class dictionary)
- gui.periodic_battles.prb_control.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.periodic_battles.prb_control.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- gui.periodic_battles.prb_control.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.periodic_battles.prb_control.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- gui.periodic_battles.prb_control.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.periodic_battles.prb_control.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- gui.periodic_battles.prb_control.actions_validator.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:07Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 22 relationships.
