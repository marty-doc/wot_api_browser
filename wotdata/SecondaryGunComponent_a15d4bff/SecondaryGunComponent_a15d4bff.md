# SecondaryGunComponent runtime API

- Module: SecondaryGunComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:48Z
- Symbols: 43
- Resources: 0

## Runtime symbols

### SecondaryGunComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "IGunComponent", 
    "ReprInjector", 
    "SecondaryGunComponent", 
    "VehicleDynamicComponent", 
    "absolute_import", 
    "createGunShootingEvents", 
    "typing"
  ]
}

### SecondaryGunComponent.IGunComponent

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

### SecondaryGunComponent.IGunComponent.shootingEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SecondaryGunComponent.IGunComponent"
}

### SecondaryGunComponent.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SecondaryGunComponent.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.ReprInjector"
}

### SecondaryGunComponent.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.ReprInjector"
}

### SecondaryGunComponent.SecondaryGunComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_onAppearanceReady", 
    "_onAppearanceReset", 
    "getGunInstallationIndex", 
    "onDestroy", 
    "onDiscreteShot", 
    "onMultiShot", 
    "shootingEvents"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.parts.guns.common.guns_interfaces.IGunComponent"
  ]
}

### SecondaryGunComponent.SecondaryGunComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.SecondaryGunComponent"
}

### SecondaryGunComponent.SecondaryGunComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.SecondaryGunComponent"
}

### SecondaryGunComponent.SecondaryGunComponent.getGunInstallationIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.SecondaryGunComponent"
}

### SecondaryGunComponent.SecondaryGunComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.SecondaryGunComponent"
}

### SecondaryGunComponent.SecondaryGunComponent.onDiscreteShot

- Kind: method
- Signature: (self, gunIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.SecondaryGunComponent"
}

### SecondaryGunComponent.SecondaryGunComponent.onMultiShot

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.SecondaryGunComponent"
}

### SecondaryGunComponent.SecondaryGunComponent.shootingEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SecondaryGunComponent.SecondaryGunComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "APPEARANCE_READY_STATE", 
    "EVENTS_PROPERTY_NAME", 
    "_VehicleDynamicComponent__appearanceReadyState", 
    "_VehicleDynamicComponent__initComponentAppearance", 
    "_VehicleDynamicComponent__initComponentAvatar", 
    "_VehicleDynamicComponent__isAppearanceReady", 
    "_VehicleDynamicComponent__isAvatarReady", 
    "_VehicleDynamicComponent__onAvatarReady", 
    "_VehicleDynamicComponent__processAppearanceReady", 
    "_collectComponentParams", 
    "_initComponent", 
    "_onAppearanceReady", 
    "_onAppearanceReset", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "_updateComponentAppearance", 
    "_updateComponentAvatar", 
    "isAppearanceReady", 
    "isComponentDestroyed", 
    "isObservedVehicle", 
    "isPlayerVehicle", 
    "lifeCycleEvents", 
    "onAppearanceComponentsReady", 
    "onAppearanceReady", 
    "onAppearanceReset", 
    "onDestroy", 
    "onLeaveWorld", 
    "onSiegeStateUpdated"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "events_containers.components.life_cycle.interfaces.ILifeCycleComponent", 
    "events_handler.EventsQuery", 
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
  ]
}

### SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

### SecondaryGunComponent.createGunShootingEvents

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

- SecondaryGunComponent.IGunComponent — DECLARES_PROPERTY → SecondaryGunComponent.IGunComponent.shootingEvents (Runtime property descriptor)
- SecondaryGunComponent.IGunComponent — INHERITS → vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- SecondaryGunComponent.ReprInjector — DECLARES_METHOD → SecondaryGunComponent.ReprInjector.simple (Runtime class dictionary)
- SecondaryGunComponent.ReprInjector — DECLARES_METHOD → SecondaryGunComponent.ReprInjector.withParent (Runtime class dictionary)
- SecondaryGunComponent.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- SecondaryGunComponent.SecondaryGunComponent — DECLARES_METHOD → SecondaryGunComponent.SecondaryGunComponent._onAppearanceReady (Runtime class dictionary)
- SecondaryGunComponent.SecondaryGunComponent — DECLARES_METHOD → SecondaryGunComponent.SecondaryGunComponent._onAppearanceReset (Runtime class dictionary)
- SecondaryGunComponent.SecondaryGunComponent — DECLARES_METHOD → SecondaryGunComponent.SecondaryGunComponent.getGunInstallationIndex (Runtime class dictionary)
- SecondaryGunComponent.SecondaryGunComponent — DECLARES_METHOD → SecondaryGunComponent.SecondaryGunComponent.onDestroy (Runtime class dictionary)
- SecondaryGunComponent.SecondaryGunComponent — DECLARES_METHOD → SecondaryGunComponent.SecondaryGunComponent.onDiscreteShot (Runtime class dictionary)
- SecondaryGunComponent.SecondaryGunComponent — DECLARES_METHOD → SecondaryGunComponent.SecondaryGunComponent.onMultiShot (Runtime class dictionary)
- SecondaryGunComponent.SecondaryGunComponent — DECLARES_PROPERTY → SecondaryGunComponent.SecondaryGunComponent.shootingEvents (Runtime property descriptor)
- SecondaryGunComponent.SecondaryGunComponent — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- SecondaryGunComponent.SecondaryGunComponent — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunComponent (Runtime class __bases__)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_METHOD → SecondaryGunComponent.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent — DECLARES_PROPERTY → SecondaryGunComponent.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- SecondaryGunComponent.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SecondaryGunComponent.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- SecondaryGunComponent.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- SecondaryGunComponent.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- SecondaryGunComponent.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- SecondaryGunComponent — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:48Z | runtime_introspection | Read-only REPL inventory: 43 symbols and 47 relationships.
