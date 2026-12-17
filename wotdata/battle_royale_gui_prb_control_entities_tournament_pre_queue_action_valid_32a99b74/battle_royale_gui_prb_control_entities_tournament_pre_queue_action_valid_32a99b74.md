# battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator runtime API

- Module: battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:09Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BattleRoyaleTournamentActionsValidator", 
    "InQueueValidator", 
    "PreQueueActionsValidator", 
    "ValidationResult", 
    "_BattleRoyaleTournamentInQueueValidator", 
    "absolute_import"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ActionsValidatorComposite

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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ActionsValidatorComposite._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ActionsValidatorComposite", 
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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ActionsValidatorComposite.addValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ActionsValidatorComposite", 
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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ActionsValidatorComposite.addWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ActionsValidatorComposite", 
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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ActionsValidatorComposite.removeValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ActionsValidatorComposite", 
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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ActionsValidatorComposite.removeWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ActionsValidatorComposite", 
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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.BattleRoyaleTournamentActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_createStateValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.BattleRoyaleTournamentActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.BattleRoyaleTournamentActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/pre_queue/action_validator.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.InQueueValidator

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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.InQueueValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.InQueueValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/actions_validator.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.PreQueueActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createPreviewVehiclesValidator", 
    "_createStateValidator", 
    "_createTutorialValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.PreQueueActionsValidator._createPreviewVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.PreQueueActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/actions_validator.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.PreQueueActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.PreQueueActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/actions_validator.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.PreQueueActionsValidator._createTutorialValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.PreQueueActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/actions_validator.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.PreQueueActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.PreQueueActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/actions_validator.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult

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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult", 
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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult", 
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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult", 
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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult"
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult"
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult"
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator._BattleRoyaleTournamentInQueueValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.InQueueValidator"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator._BattleRoyaleTournamentInQueueValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator._BattleRoyaleTournamentInQueueValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/pre_queue/action_validator.py", 
    "first_line": 12, 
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

- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ActionsValidatorComposite — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ActionsValidatorComposite — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ActionsValidatorComposite — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ActionsValidatorComposite — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ActionsValidatorComposite — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ActionsValidatorComposite — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.BattleRoyaleTournamentActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.BattleRoyaleTournamentActionsValidator._createStateValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.BattleRoyaleTournamentActionsValidator — INHERITS → gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.InQueueValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.InQueueValidator._validate (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.InQueueValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.PreQueueActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.PreQueueActionsValidator._createPreviewVehiclesValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.PreQueueActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.PreQueueActionsValidator._createStateValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.PreQueueActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.PreQueueActionsValidator._createTutorialValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.PreQueueActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.PreQueueActionsValidator._createVehiclesValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.PreQueueActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult._asdict (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult._make (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult._replace (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult.ctx (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult.isValid (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult.restriction (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator._BattleRoyaleTournamentInQueueValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator._BattleRoyaleTournamentInQueueValidator._validate (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.action_validator._BattleRoyaleTournamentInQueueValidator — INHERITS → gui.prb_control.entities.base.pre_queue.actions_validator.InQueueValidator (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:09Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 24 relationships.
