# gui.prb_control.entities.base.pre_queue.actions_validator runtime API

- Module: gui.prb_control.entities.base.pre_queue.actions_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:45Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.pre_queue.actions_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BaseActionsValidator", 
    "CurrentPreviewVehicleActionsValidator", 
    "CurrentVehicleActionsValidator", 
    "InQueueValidator", 
    "PreQueueActionsValidator", 
    "TutorialActionsValidator", 
    "ValidationResult", 
    "typing"
  ]
}

### gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite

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

### gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite"
}

### gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite.addValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite"
}

### gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite.addWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite"
}

### gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite"
}

### gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite"
}

### gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator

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

### gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator"
}

### gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator"
}

### gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator"
}

### gui.prb_control.entities.base.pre_queue.actions_validator.CurrentPreviewVehicleActionsValidator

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

### gui.prb_control.entities.base.pre_queue.actions_validator.CurrentPreviewVehicleActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.CurrentPreviewVehicleActionsValidator"
}

### gui.prb_control.entities.base.pre_queue.actions_validator.CurrentVehicleActionsValidator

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

### gui.prb_control.entities.base.pre_queue.actions_validator.CurrentVehicleActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.CurrentVehicleActionsValidator"
}

### gui.prb_control.entities.base.pre_queue.actions_validator.InQueueValidator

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

### gui.prb_control.entities.base.pre_queue.actions_validator.InQueueValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.InQueueValidator"
}

### gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
}

### gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
}

### gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
}

### gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
}

### gui.prb_control.entities.base.pre_queue.actions_validator.TutorialActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_TutorialActionsValidator__tutorialLoader", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### gui.prb_control.entities.base.pre_queue.actions_validator.TutorialActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.TutorialActionsValidator"
}

### gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult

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

### gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult"
}

### gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult"
}

### gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult"
}

### gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult"
}

### gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult"
}

### gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.actions_validator.CurrentPreviewVehicleActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.actions_validator.CurrentPreviewVehicleActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.CurrentPreviewVehicleActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.actions_validator.CurrentVehicleActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.actions_validator.CurrentVehicleActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.CurrentVehicleActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.actions_validator.InQueueValidator — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.actions_validator.InQueueValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.InQueueValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.actions_validator.TutorialActionsValidator — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.actions_validator.TutorialActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.TutorialActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.actions_validator — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:45Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 31 relationships.
