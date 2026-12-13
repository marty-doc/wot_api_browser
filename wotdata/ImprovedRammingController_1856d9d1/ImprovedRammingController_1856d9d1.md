# ImprovedRammingController runtime API

- Module: ImprovedRammingController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:36Z
- Symbols: 38
- Resources: 0

## Runtime symbols

### ImprovedRammingController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "IMechanicComponent", 
    "ImprovedRammingController", 
    "ReprInjector", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import"
  ]
}

### ImprovedRammingController.IMechanicComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleSlotComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

### ImprovedRammingController.ImprovedRammingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent"
  ]
}

### ImprovedRammingController.ImprovedRammingController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ImprovedRammingController.ImprovedRammingController"
}

### ImprovedRammingController.ReprInjector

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

### ImprovedRammingController.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.ReprInjector"
}

### ImprovedRammingController.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.ReprInjector"
}

### ImprovedRammingController.VehicleDynamicComponent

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

### ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleMechanicKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "uniqueName"
  ], 
  "bases": [
    "items.vehicle_mechanics_types.VehicleMechanicKey"
  ]
}

### ImprovedRammingController.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ImprovedRammingController.VehicleMechanicKey"
}

### ImprovedRammingController.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ImprovedRammingController.IMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- ImprovedRammingController.IMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- ImprovedRammingController.ImprovedRammingController — DECLARES_PROPERTY → ImprovedRammingController.ImprovedRammingController.vehicleMechanicKey (Runtime property descriptor)
- ImprovedRammingController.ImprovedRammingController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- ImprovedRammingController.ImprovedRammingController — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- ImprovedRammingController.ReprInjector — DECLARES_METHOD → ImprovedRammingController.ReprInjector.simple (Runtime class dictionary)
- ImprovedRammingController.ReprInjector — DECLARES_METHOD → ImprovedRammingController.ReprInjector.withParent (Runtime class dictionary)
- ImprovedRammingController.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_METHOD → ImprovedRammingController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent — DECLARES_PROPERTY → ImprovedRammingController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- ImprovedRammingController.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ImprovedRammingController.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- ImprovedRammingController.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- ImprovedRammingController.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- ImprovedRammingController.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- ImprovedRammingController.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- ImprovedRammingController.VehicleMechanicKey — DECLARES_PROPERTY → ImprovedRammingController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- ImprovedRammingController.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:36Z | runtime_introspection | Read-only REPL inventory: 38 symbols and 43 relationships.
