# LowChargeShotPublicController runtime API

- Module: LowChargeShotPublicController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:49Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### LowChargeShotPublicController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "DEFAULT_MECHANIC_STATE", 
    "IMechanicStatesComponent", 
    "IVehicleGunSlotComponent", 
    "LowChargeShotPublicController", 
    "LowChargeShotPublicMechanicState", 
    "ReprInjector", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createLowChargeShotPublicStatesEvents", 
    "getVehicleDescrMechanicParams", 
    "typing"
  ]
}

### LowChargeShotPublicController.DEFAULT_MECHANIC_STATE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState"
}

### LowChargeShotPublicController.IMechanicStatesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getMechanicState", 
    "statesEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### LowChargeShotPublicController.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.IMechanicStatesComponent"
}

### LowChargeShotPublicController.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LowChargeShotPublicController.IMechanicStatesComponent"
}

### LowChargeShotPublicController.IVehicleGunSlotComponent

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

### LowChargeShotPublicController.IVehicleGunSlotComponent.getGunInstallationIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.IVehicleGunSlotComponent"
}

### LowChargeShotPublicController.IVehicleGunSlotComponent.getVehicleSlotName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.IVehicleGunSlotComponent"
}

### LowChargeShotPublicController.LowChargeShotPublicController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_LowChargeShotPublicController__updateMechanicState", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "getComponentParams", 
    "getMechanicState", 
    "onDestroy", 
    "set_stateStatus", 
    "statesEvents"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.components.component_interfaces.IVehicleGunSlotComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### LowChargeShotPublicController.LowChargeShotPublicController._LowChargeShotPublicController__updateMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.LowChargeShotPublicController"
}

### LowChargeShotPublicController.LowChargeShotPublicController._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.LowChargeShotPublicController"
}

### LowChargeShotPublicController.LowChargeShotPublicController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.LowChargeShotPublicController"
}

### LowChargeShotPublicController.LowChargeShotPublicController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.LowChargeShotPublicController"
}

### LowChargeShotPublicController.LowChargeShotPublicController.getComponentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.LowChargeShotPublicController"
}

### LowChargeShotPublicController.LowChargeShotPublicController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.LowChargeShotPublicController"
}

### LowChargeShotPublicController.LowChargeShotPublicController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.LowChargeShotPublicController"
}

### LowChargeShotPublicController.LowChargeShotPublicController.set_stateStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.LowChargeShotPublicController"
}

### LowChargeShotPublicController.LowChargeShotPublicController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LowChargeShotPublicController.LowChargeShotPublicController"
}

### LowChargeShotPublicController.LowChargeShotPublicMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "fromComponentStatus", 
    "isTransition"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### LowChargeShotPublicController.LowChargeShotPublicMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, state, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.LowChargeShotPublicMechanicState"
}

### LowChargeShotPublicController.LowChargeShotPublicMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.LowChargeShotPublicMechanicState"
}

### LowChargeShotPublicController.ReprInjector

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

### LowChargeShotPublicController.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.ReprInjector"
}

### LowChargeShotPublicController.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.ReprInjector"
}

### LowChargeShotPublicController.VehicleDynamicComponent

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

### LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleMechanicKeys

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

### LowChargeShotPublicController.createLowChargeShotPublicStatesEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### LowChargeShotPublicController.getVehicleDescrMechanicParams

- Kind: function
- Signature: (vehicleDescriptor, mechanicKey)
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

- LowChargeShotPublicController.IMechanicStatesComponent — DECLARES_METHOD → LowChargeShotPublicController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- LowChargeShotPublicController.IMechanicStatesComponent — DECLARES_PROPERTY → LowChargeShotPublicController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- LowChargeShotPublicController.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- LowChargeShotPublicController.IVehicleGunSlotComponent — DECLARES_METHOD → LowChargeShotPublicController.IVehicleGunSlotComponent.getGunInstallationIndex (Runtime class dictionary)
- LowChargeShotPublicController.IVehicleGunSlotComponent — DECLARES_METHOD → LowChargeShotPublicController.IVehicleGunSlotComponent.getVehicleSlotName (Runtime class dictionary)
- LowChargeShotPublicController.IVehicleGunSlotComponent — INHERITS → vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- LowChargeShotPublicController.LowChargeShotPublicController — DECLARES_METHOD → LowChargeShotPublicController.LowChargeShotPublicController._LowChargeShotPublicController__updateMechanicState (Runtime class dictionary)
- LowChargeShotPublicController.LowChargeShotPublicController — DECLARES_METHOD → LowChargeShotPublicController.LowChargeShotPublicController._collectComponentParams (Runtime class dictionary)
- LowChargeShotPublicController.LowChargeShotPublicController — DECLARES_METHOD → LowChargeShotPublicController.LowChargeShotPublicController._onAppearanceReady (Runtime class dictionary)
- LowChargeShotPublicController.LowChargeShotPublicController — DECLARES_METHOD → LowChargeShotPublicController.LowChargeShotPublicController._onComponentAppearanceUpdate (Runtime class dictionary)
- LowChargeShotPublicController.LowChargeShotPublicController — DECLARES_METHOD → LowChargeShotPublicController.LowChargeShotPublicController.getComponentParams (Runtime class dictionary)
- LowChargeShotPublicController.LowChargeShotPublicController — DECLARES_METHOD → LowChargeShotPublicController.LowChargeShotPublicController.getMechanicState (Runtime class dictionary)
- LowChargeShotPublicController.LowChargeShotPublicController — DECLARES_METHOD → LowChargeShotPublicController.LowChargeShotPublicController.onDestroy (Runtime class dictionary)
- LowChargeShotPublicController.LowChargeShotPublicController — DECLARES_METHOD → LowChargeShotPublicController.LowChargeShotPublicController.set_stateStatus (Runtime class dictionary)
- LowChargeShotPublicController.LowChargeShotPublicController — DECLARES_PROPERTY → LowChargeShotPublicController.LowChargeShotPublicController.statesEvents (Runtime property descriptor)
- LowChargeShotPublicController.LowChargeShotPublicController — INHERITS → vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- LowChargeShotPublicController.LowChargeShotPublicController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- LowChargeShotPublicController.LowChargeShotPublicController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- LowChargeShotPublicController.LowChargeShotPublicMechanicState — DECLARES_METHOD → LowChargeShotPublicController.LowChargeShotPublicMechanicState.fromComponentStatus (Runtime class dictionary)
- LowChargeShotPublicController.LowChargeShotPublicMechanicState — DECLARES_METHOD → LowChargeShotPublicController.LowChargeShotPublicMechanicState.isTransition (Runtime class dictionary)
- LowChargeShotPublicController.LowChargeShotPublicMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState (Runtime class __bases__)
- LowChargeShotPublicController.LowChargeShotPublicMechanicState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- LowChargeShotPublicController.ReprInjector — DECLARES_METHOD → LowChargeShotPublicController.ReprInjector.simple (Runtime class dictionary)
- LowChargeShotPublicController.ReprInjector — DECLARES_METHOD → LowChargeShotPublicController.ReprInjector.withParent (Runtime class dictionary)
- LowChargeShotPublicController.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotPublicController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent — DECLARES_PROPERTY → LowChargeShotPublicController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- LowChargeShotPublicController.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LowChargeShotPublicController.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- LowChargeShotPublicController.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- LowChargeShotPublicController.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- LowChargeShotPublicController.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- LowChargeShotPublicController.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- LowChargeShotPublicController — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState (Instance found in module global namespace)
- LowChargeShotPublicController — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:49Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 60 relationships.
