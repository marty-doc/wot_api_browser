# grinch.gui.prb_control.entities.pre_queue.actions_validator runtime API

- Module: grinch.gui.prb_control.entities.pre_queue.actions_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:40Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### grinch.gui.prb_control.entities.pre_queue.actions_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BaseActionsValidator", 
    "GrinchActionsValidator", 
    "GrinchPrimeTimeValidator", 
    "GrinchVehicleValidator", 
    "IGrinchController", 
    "PreQueueActionsValidator", 
    "PrimeTimeValidator", 
    "ValidationResult", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite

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

### grinch.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator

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

### grinch.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.GrinchActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.GrinchActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.GrinchActionsValidator"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.GrinchActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.GrinchActionsValidator"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.GrinchPrimeTimeValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_GrinchPrimeTimeValidator__grinchCtrl", 
    "_getController"
  ], 
  "bases": [
    "gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.GrinchPrimeTimeValidator._getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.GrinchPrimeTimeValidator"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.GrinchVehicleValidator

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

### grinch.gui.prb_control.entities.pre_queue.actions_validator.GrinchVehicleValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.GrinchVehicleValidator"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController.getSquadConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController.isEventPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController.prbHintManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController.selectMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator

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

### grinch.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.PrimeTimeValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getController", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.PrimeTimeValidator._getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.PrimeTimeValidator"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.PrimeTimeValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.PrimeTimeValidator"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult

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

### grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

### grinch.gui.prb_control.entities.pre_queue.actions_validator.g_currentVehicle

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.GrinchActionsValidator — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.GrinchActionsValidator._createStateValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.GrinchActionsValidator — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.GrinchActionsValidator._createVehiclesValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.GrinchActionsValidator — INHERITS → gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.GrinchPrimeTimeValidator — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.GrinchPrimeTimeValidator._getController (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.GrinchPrimeTimeValidator — INHERITS → gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.GrinchVehicleValidator — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.GrinchVehicleValidator._validate (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.GrinchVehicleValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController — DECLARES_PROPERTY → grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.IGrinchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.PrimeTimeValidator — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.PrimeTimeValidator._getController (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.PrimeTimeValidator — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.PrimeTimeValidator._validate (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.PrimeTimeValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._make (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._replace (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- grinch.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.actions_validator — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- grinch.gui.prb_control.entities.pre_queue.actions_validator — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:08Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 46 relationships.
