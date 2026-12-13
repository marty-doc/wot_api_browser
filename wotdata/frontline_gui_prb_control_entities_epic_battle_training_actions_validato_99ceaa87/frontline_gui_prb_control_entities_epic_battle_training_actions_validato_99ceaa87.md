# frontline.gui.prb_control.entities.epic_battle_training.actions_validator runtime API

- Module: frontline.gui.prb_control.entities.epic_battle_training.actions_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:36Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BaseActionsValidator", 
    "LegacyVehicleValid", 
    "TrainingActionsValidator", 
    "TrainingIntroActionsValidator", 
    "TrainingIsLoaded", 
    "ValidationResult", 
    "absolute_import", 
    "g_eventDispatcher"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ActionsValidatorComposite

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ActionsValidatorComposite._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ActionsValidatorComposite"
}

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ActionsValidatorComposite.addValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ActionsValidatorComposite"
}

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ActionsValidatorComposite.addWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ActionsValidatorComposite"
}

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ActionsValidatorComposite.removeValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ActionsValidatorComposite"
}

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ActionsValidatorComposite.removeWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ActionsValidatorComposite"
}

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.BaseActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_isEnabled", 
    "_validate", 
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.BaseActionsValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.actions_validator.BaseActionsValidator"
}

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.BaseActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.actions_validator.BaseActionsValidator"
}

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.BaseActionsValidator.canPlayerDoAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.actions_validator.BaseActionsValidator"
}

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.LegacyVehicleValid

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.LegacyVehicleValid._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.actions_validator.LegacyVehicleValid"
}

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.TrainingActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "frontline.gui.prb_control.entities.epic_battle_training.actions_validator.TrainingIntroActionsValidator"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.TrainingIntroActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.TrainingIsLoaded

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.TrainingIsLoaded._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.actions_validator.TrainingIsLoaded"
}

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ValidationResult(isValid, restriction, ctx)

Attributes JSON:
{
  "attribute_count": 15, 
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

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult"
}

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult"
}

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult"
}

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult"
}

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult"
}

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult"
}

### frontline.gui.prb_control.entities.epic_battle_training.actions_validator.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ActionsValidatorComposite — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.actions_validator.BaseActionsValidator — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.actions_validator.BaseActionsValidator — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.actions_validator.BaseActionsValidator — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.actions_validator.BaseActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.actions_validator.LegacyVehicleValid — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.actions_validator.LegacyVehicleValid._validate (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.actions_validator.LegacyVehicleValid — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.actions_validator.TrainingActionsValidator — INHERITS → frontline.gui.prb_control.entities.epic_battle_training.actions_validator.TrainingIntroActionsValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.actions_validator.TrainingIntroActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.actions_validator.TrainingIsLoaded — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.actions_validator.TrainingIsLoaded._validate (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.actions_validator.TrainingIsLoaded — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult._make (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult._replace (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult — DECLARES_PROPERTY → frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult — DECLARES_PROPERTY → frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult — DECLARES_PROPERTY → frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic_battle_training.actions_validator.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.actions_validator — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:51Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 24 relationships.
- 2026-12-13T12:17:36Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 24 relationships.
