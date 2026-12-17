# vehicles.parts.guns.auto_shoot.guns_interfaces runtime API

- Module: vehicles.parts.guns.auto_shoot.guns_interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:53Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### vehicles.parts.guns.auto_shoot.guns_interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "IAutoShootDispersionState", 
    "IAutoShootGunComponent", 
    "IAutoShootGunComponentState", 
    "IAutoShootingEvents", 
    "IAutoShootingEventsLogic", 
    "IAutoShootingListener", 
    "IAutoShootingListenerLogic", 
    "IGunComponent", 
    "IGunShootingEvents", 
    "IGunShootingListener", 
    "absolute_import"
  ]
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootDispersionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getCurrentDispersionFactor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootDispersionState.getCurrentDispersionFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootDispersionState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getComponentState", 
    "getDispersionState"
  ], 
  "bases": [
    "vehicles.parts.guns.common.guns_interfaces.IGunComponent"
  ]
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent.getComponentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent.getDispersionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getDefaultShotRatePerSecond", 
    "getGroupShotInterval", 
    "getShotRatePerSecond", 
    "isContinuousShooting", 
    "isShooting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState.getDefaultShotRatePerSecond

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState.getGroupShotInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState.getShotRatePerSecond

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState.isContinuousShooting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState.isShooting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingEvents", 
    "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEventsLogic"
  ]
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEventsLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "onBurstActivation", 
    "onBurstDeactivation", 
    "onContinuousBurstActivation", 
    "onContinuousBurstDeactivation", 
    "onContinuousBurstUpdate", 
    "onShotRateUpdate", 
    "updateAutoShootingState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEventsLogic.updateAutoShootingState

- Kind: method
- Signature: (self, componentState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEventsLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingListener", 
    "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic"
  ]
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onBurstActivation", 
    "onBurstDeactivation", 
    "onContinuousBurstActivation", 
    "onContinuousBurstDeactivation", 
    "onContinuousBurstUpdate", 
    "onShotRateUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onBurstActivation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onBurstDeactivation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onContinuousBurstActivation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onContinuousBurstDeactivation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onContinuousBurstUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onShotRateUpdate

- Kind: method
- Signature: (self, rate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IGunComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "shootingEvents"
  ], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleGunSlotComponent"
  ]
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IGunComponent.shootingEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IGunComponent"
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IGunShootingEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic"
  ]
}

### vehicles.parts.guns.auto_shoot.guns_interfaces.IGunShootingListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainerListener", 
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootDispersionState — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootDispersionState.getCurrentDispersionFactor (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootDispersionState — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState.getDefaultShotRatePerSecond (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState.getGroupShotInterval (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState.getShotRatePerSecond (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState.isContinuousShooting (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState.isShooting (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent.getComponentState (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent.getDispersionState (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunComponent (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEventsLogic — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEventsLogic.updateAutoShootingState (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEventsLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEvents — INHERITS → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEvents — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingEvents (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onBurstActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onBurstDeactivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onContinuousBurstActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onContinuousBurstDeactivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onContinuousBurstUpdate (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onShotRateUpdate (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListener — INHERITS → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListener — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingListener (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IGunComponent — DECLARES_PROPERTY → vehicles.parts.guns.auto_shoot.guns_interfaces.IGunComponent.shootingEvents (Runtime property descriptor)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IGunComponent — INHERITS → vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IGunShootingEvents — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IGunShootingEvents — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IGunShootingListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IGunShootingListener — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:53Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 30 relationships.
