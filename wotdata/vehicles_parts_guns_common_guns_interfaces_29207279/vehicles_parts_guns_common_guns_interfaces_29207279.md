# vehicles.parts.guns.common.guns_interfaces runtime API

- Module: vehicles.parts.guns.common.guns_interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:50Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### vehicles.parts.guns.common.guns_interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "IClientEventsContainer", 
    "IClientEventsContainerListener", 
    "IGunComponent", 
    "IGunShootingEvents", 
    "IGunShootingEventsLogic", 
    "IGunShootingListener", 
    "IGunShootingListenerLogic", 
    "IVehicleGunSlotComponent", 
    "absolute_import", 
    "typing"
  ]
}

### vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "attachCFGEvents", 
    "debugEvents", 
    "destroy", 
    "hasListeners", 
    "lateSubscribe", 
    "onEventsContainerDestroy", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.attachCFGEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer"
}

### vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.debugEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer"
}

### vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer"
}

### vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.hasListeners

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer"
}

### vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer"
}

### vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.unsubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer"
}

### vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo", 
    "unsubscribeFrom"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener"
}

### vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener.subscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener"
}

### vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener.unsubscribeFrom

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener"
}

### vehicles.parts.guns.common.guns_interfaces.IGunComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "shootingEvents"
  ], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleGunSlotComponent"
  ]
}

### vehicles.parts.guns.common.guns_interfaces.IGunComponent.shootingEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IGunComponent"
}

### vehicles.parts.guns.common.guns_interfaces.IGunShootingEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic"
  ]
}

### vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "onAppearanceReady", 
    "onDiscreteShot", 
    "onMultiShot", 
    "processAppearanceReady", 
    "processAppearanceReset", 
    "processDiscreteShot", 
    "processMultiShot"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic.processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic"
}

### vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic.processAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic"
}

### vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic.processDiscreteShot

- Kind: method
- Signature: (self, gunIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic"
}

### vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic.processMultiShot

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic"
}

### vehicles.parts.guns.common.guns_interfaces.IGunShootingListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainerListener", 
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic"
  ]
}

### vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "onAppearanceReady", 
    "onDiscreteShot", 
    "onMultiShot"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic"
}

### vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic.onDiscreteShot

- Kind: method
- Signature: (self, gunIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic"
}

### vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic.onMultiShot

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic"
}

### vehicles.parts.guns.common.guns_interfaces.IVehicleGunSlotComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getGunInstallationIndex", 
    "getVehicleSlotName"
  ], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleSlotComponent"
  ]
}

### vehicles.parts.guns.common.guns_interfaces.IVehicleGunSlotComponent.getGunInstallationIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IVehicleGunSlotComponent"
}

### vehicles.parts.guns.common.guns_interfaces.IVehicleGunSlotComponent.getVehicleSlotName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IVehicleGunSlotComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener — DECLARES_METHOD → vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener.lateSubscribeTo (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener — DECLARES_METHOD → vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener.subscribeTo (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener — DECLARES_METHOD → vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener.unsubscribeFrom (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.attachCFGEvents (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.debugEvents (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.destroy (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.lateSubscribe (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.unsubscribe (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer — DECLARES_PROPERTY → vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.hasListeners (Runtime property descriptor)
- vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.common.guns_interfaces.IGunComponent — DECLARES_PROPERTY → vehicles.parts.guns.common.guns_interfaces.IGunComponent.shootingEvents (Runtime property descriptor)
- vehicles.parts.guns.common.guns_interfaces.IGunComponent — INHERITS → vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic — DECLARES_METHOD → vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic.processAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic — DECLARES_METHOD → vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic.processAppearanceReset (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic — DECLARES_METHOD → vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic.processDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic — DECLARES_METHOD → vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic.processMultiShot (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingEvents — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingEvents — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic.onAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic.onDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic.onMultiShot (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingListener — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.common.guns_interfaces.IVehicleGunSlotComponent — DECLARES_METHOD → vehicles.parts.guns.common.guns_interfaces.IVehicleGunSlotComponent.getGunInstallationIndex (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IVehicleGunSlotComponent — DECLARES_METHOD → vehicles.parts.guns.common.guns_interfaces.IVehicleGunSlotComponent.getVehicleSlotName (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IVehicleGunSlotComponent — INHERITS → vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- vehicles.parts.guns.common.guns_interfaces — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:50Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 30 relationships.
