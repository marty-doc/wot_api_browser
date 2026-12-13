# vehicles.parts.guns.common runtime API

- Module: vehicles.parts.guns.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:50Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### vehicles.parts.guns.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "GunShootingCoreIntegration", 
    "GunShootingCustomIntegrations", 
    "GunShootingEvents", 
    "GunShootingEventsDebugger", 
    "IGunComponent", 
    "IGunShootingEvents", 
    "IGunShootingEventsLogic", 
    "IGunShootingListener", 
    "IGunShootingListenerLogic", 
    "absolute_import", 
    "activateEventsContainer", 
    "createGunShootingEvents", 
    "custom_integrations", 
    "guns_interfaces", 
    "shooting_events", 
    "typing"
  ]
}

### vehicles.parts.guns.common.GunShootingCoreIntegration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "onDiscreteShot", 
    "onMultiShot"
  ], 
  "bases": [
    "vehicles.components.component_events.VehicleComponentEventsCoreIntegration", 
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic"
  ]
}

### vehicles.parts.guns.common.GunShootingCoreIntegration.onDiscreteShot

- Kind: method
- Signature: (self, gunIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.GunShootingCoreIntegration"
}

### vehicles.parts.guns.common.GunShootingCoreIntegration.onMultiShot

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.GunShootingCoreIntegration"
}

### vehicles.parts.guns.common.GunShootingCustomIntegrations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_processAvatarSingleDiscreteShot", 
    "isAppearanceReady", 
    "isObservedVehicle", 
    "isPlayerVehicle", 
    "onAppearanceReady", 
    "onDiscreteShot", 
    "onEventsContainerDestroy", 
    "onMultiShot"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic"
  ]
}

### vehicles.parts.guns.common.GunShootingCustomIntegrations._processAvatarSingleDiscreteShot

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.GunShootingCustomIntegrations"
}

### vehicles.parts.guns.common.GunShootingCustomIntegrations.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.GunShootingCustomIntegrations"
}

### vehicles.parts.guns.common.GunShootingCustomIntegrations.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.GunShootingCustomIntegrations"
}

### vehicles.parts.guns.common.GunShootingCustomIntegrations.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.GunShootingCustomIntegrations"
}

### vehicles.parts.guns.common.GunShootingCustomIntegrations.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.GunShootingCustomIntegrations"
}

### vehicles.parts.guns.common.GunShootingCustomIntegrations.onDiscreteShot

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.GunShootingCustomIntegrations"
}

### vehicles.parts.guns.common.GunShootingCustomIntegrations.onEventsContainerDestroy

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.GunShootingCustomIntegrations"
}

### vehicles.parts.guns.common.GunShootingCustomIntegrations.onMultiShot

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.GunShootingCustomIntegrations"
}

### vehicles.parts.guns.common.GunShootingEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_GunShootingEvents__lateAppearanceReady", 
    "_createCoreIntegration", 
    "_createEventsDebugger", 
    "_getComponent", 
    "_lateSubscribe", 
    "destroy", 
    "lateSubscribe", 
    "processAppearanceReady", 
    "processAppearanceReset", 
    "processDiscreteShot", 
    "processMultiShot"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic"
  ]
}

### vehicles.parts.guns.common.GunShootingEvents._GunShootingEvents__lateAppearanceReady

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.GunShootingEvents"
}

### vehicles.parts.guns.common.GunShootingEvents._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.GunShootingEvents"
}

### vehicles.parts.guns.common.GunShootingEvents._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.GunShootingEvents"
}

### vehicles.parts.guns.common.GunShootingEvents._getComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.GunShootingEvents"
}

### vehicles.parts.guns.common.GunShootingEvents._lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.GunShootingEvents"
}

### vehicles.parts.guns.common.GunShootingEvents.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.GunShootingEvents"
}

### vehicles.parts.guns.common.GunShootingEvents.lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.GunShootingEvents"
}

### vehicles.parts.guns.common.GunShootingEvents.processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.GunShootingEvents"
}

### vehicles.parts.guns.common.GunShootingEvents.processAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.GunShootingEvents"
}

### vehicles.parts.guns.common.GunShootingEvents.processDiscreteShot

- Kind: method
- Signature: (self, gunIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.GunShootingEvents"
}

### vehicles.parts.guns.common.GunShootingEvents.processMultiShot

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.GunShootingEvents"
}

### vehicles.parts.guns.common.GunShootingEventsDebugger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "IGNORED_EVENTS", 
    "_EVENTS_DEBUG_PREFIX"
  ], 
  "bases": [
    "events_containers.components.common.events.ClientComponentEventsDebugger"
  ]
}

### vehicles.parts.guns.common.IGunComponent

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

### vehicles.parts.guns.common.IGunComponent.shootingEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.common.IGunComponent"
}

### vehicles.parts.guns.common.IGunShootingEvents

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

### vehicles.parts.guns.common.IGunShootingEventsLogic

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

### vehicles.parts.guns.common.IGunShootingEventsLogic.processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.IGunShootingEventsLogic"
}

### vehicles.parts.guns.common.IGunShootingEventsLogic.processAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.IGunShootingEventsLogic"
}

### vehicles.parts.guns.common.IGunShootingEventsLogic.processDiscreteShot

- Kind: method
- Signature: (self, gunIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.IGunShootingEventsLogic"
}

### vehicles.parts.guns.common.IGunShootingEventsLogic.processMultiShot

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.IGunShootingEventsLogic"
}

### vehicles.parts.guns.common.IGunShootingListener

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

### vehicles.parts.guns.common.IGunShootingListenerLogic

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

### vehicles.parts.guns.common.IGunShootingListenerLogic.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.IGunShootingListenerLogic"
}

### vehicles.parts.guns.common.IGunShootingListenerLogic.onDiscreteShot

- Kind: method
- Signature: (self, gunIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.IGunShootingListenerLogic"
}

### vehicles.parts.guns.common.IGunShootingListenerLogic.onMultiShot

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.IGunShootingListenerLogic"
}

### vehicles.parts.guns.common.activateEventsContainer

- Kind: function
- Signature: (withDebug=True, withCGF=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.parts.guns.common.createGunShootingEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.parts.guns.common.GunShootingCoreIntegration — DECLARES_METHOD → vehicles.parts.guns.common.GunShootingCoreIntegration.onDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingCoreIntegration — DECLARES_METHOD → vehicles.parts.guns.common.GunShootingCoreIntegration.onMultiShot (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingCoreIntegration — INHERITS → vehicles.components.component_events.VehicleComponentEventsCoreIntegration (Runtime class __bases__)
- vehicles.parts.guns.common.GunShootingCoreIntegration — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.common.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.common.GunShootingCustomIntegrations._processAvatarSingleDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.common.GunShootingCustomIntegrations.isAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.common.GunShootingCustomIntegrations.isObservedVehicle (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.common.GunShootingCustomIntegrations.isPlayerVehicle (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.common.GunShootingCustomIntegrations.onAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.common.GunShootingCustomIntegrations.onDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.common.GunShootingCustomIntegrations.onEventsContainerDestroy (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.common.GunShootingCustomIntegrations.onMultiShot (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingCustomIntegrations — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.parts.guns.common.GunShootingCustomIntegrations — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.common.GunShootingEventsDebugger — INHERITS → events_containers.components.common.events.ClientComponentEventsDebugger (Runtime class __bases__)
- vehicles.parts.guns.common.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.common.GunShootingEvents._GunShootingEvents__lateAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.common.GunShootingEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.common.GunShootingEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.common.GunShootingEvents._getComponent (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.common.GunShootingEvents._lateSubscribe (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.common.GunShootingEvents.destroy (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.common.GunShootingEvents.lateSubscribe (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.common.GunShootingEvents.processAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.common.GunShootingEvents.processAppearanceReset (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.common.GunShootingEvents.processDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.common.GunShootingEvents.processMultiShot (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingEvents — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.parts.guns.common.GunShootingEvents — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.common.IGunComponent — DECLARES_PROPERTY → vehicles.parts.guns.common.IGunComponent.shootingEvents (Runtime property descriptor)
- vehicles.parts.guns.common.IGunComponent — INHERITS → vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- vehicles.parts.guns.common.IGunShootingEventsLogic — DECLARES_METHOD → vehicles.parts.guns.common.IGunShootingEventsLogic.processAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.common.IGunShootingEventsLogic — DECLARES_METHOD → vehicles.parts.guns.common.IGunShootingEventsLogic.processAppearanceReset (Runtime class dictionary)
- vehicles.parts.guns.common.IGunShootingEventsLogic — DECLARES_METHOD → vehicles.parts.guns.common.IGunShootingEventsLogic.processDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.common.IGunShootingEventsLogic — DECLARES_METHOD → vehicles.parts.guns.common.IGunShootingEventsLogic.processMultiShot (Runtime class dictionary)
- vehicles.parts.guns.common.IGunShootingEventsLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.common.IGunShootingEvents — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.parts.guns.common.IGunShootingEvents — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.common.IGunShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.common.IGunShootingListenerLogic.onAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.common.IGunShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.common.IGunShootingListenerLogic.onDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.common.IGunShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.common.IGunShootingListenerLogic.onMultiShot (Runtime class dictionary)
- vehicles.parts.guns.common.IGunShootingListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.common.IGunShootingListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.parts.guns.common.IGunShootingListener — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.common — IMPORTS → typing (Runtime module namespace reference)
- vehicles.parts.guns.common — IMPORTS → vehicles.parts.guns.common.custom_integrations (Runtime module namespace reference)
- vehicles.parts.guns.common — IMPORTS → vehicles.parts.guns.common.guns_interfaces (Runtime module namespace reference)
- vehicles.parts.guns.common — IMPORTS → vehicles.parts.guns.common.shooting_events (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:50Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 47 relationships.
