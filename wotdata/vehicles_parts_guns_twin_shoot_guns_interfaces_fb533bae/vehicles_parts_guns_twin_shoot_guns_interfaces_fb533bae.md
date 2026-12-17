# vehicles.parts.guns.twin_shoot.guns_interfaces runtime API

- Module: vehicles.parts.guns.twin_shoot.guns_interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:54Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### vehicles.parts.guns.twin_shoot.guns_interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IGunComponent", 
    "IGunShootingEvents", 
    "IGunShootingListener", 
    "ITwinShootGunComponent", 
    "ITwinShootingEvents", 
    "ITwinShootingEventsLogic", 
    "ITwinShootingListener", 
    "ITwinShootingListenerLogic", 
    "absolute_import", 
    "typing"
  ]
}

### vehicles.parts.guns.twin_shoot.guns_interfaces.IGunComponent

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

### vehicles.parts.guns.twin_shoot.guns_interfaces.IGunComponent.shootingEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.twin_shoot.guns_interfaces.IGunComponent"
}

### vehicles.parts.guns.twin_shoot.guns_interfaces.IGunShootingEvents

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

### vehicles.parts.guns.twin_shoot.guns_interfaces.IGunShootingListener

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

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getActiveGunIndexes", 
    "getAfterShotDelay", 
    "getNextGunIndexes", 
    "isDoubleBarrelMode"
  ], 
  "bases": [
    "vehicles.parts.guns.common.guns_interfaces.IGunComponent"
  ]
}

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent.getActiveGunIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/guns_interfaces.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent.getAfterShotDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/guns_interfaces.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent.getNextGunIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/guns_interfaces.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent.isDoubleBarrelMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/guns_interfaces.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingEvents", 
    "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic"
  ]
}

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onActiveGunsUpdate", 
    "onAnimatedGunsUpdate", 
    "processNextGunsUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic.processNextGunsUpdate

- Kind: method
- Signature: (self, nextGunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nextGunIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/guns_interfaces.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingListener", 
    "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic"
  ]
}

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onActiveGunsUpdate", 
    "onAnimatedGunsUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic.onActiveGunsUpdate

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/guns_interfaces.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic.onAnimatedGunsUpdate

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/guns_interfaces.py", 
    "first_line": 47, 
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

- vehicles.parts.guns.twin_shoot.guns_interfaces.IGunComponent — DECLARES_PROPERTY → vehicles.parts.guns.twin_shoot.guns_interfaces.IGunComponent.shootingEvents (Runtime property descriptor)
- vehicles.parts.guns.twin_shoot.guns_interfaces.IGunComponent — INHERITS → vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces.IGunShootingEvents — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces.IGunShootingEvents — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces.IGunShootingListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces.IGunShootingListener — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent.getActiveGunIndexes (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent.getAfterShotDelay (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent.getNextGunIndexes (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent.isDoubleBarrelMode (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunComponent (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic.processNextGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEvents — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingEvents (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEvents — INHERITS → vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic.onActiveGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic.onAnimatedGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListener — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingListener (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListener — INHERITS → vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:54Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 21 relationships.
