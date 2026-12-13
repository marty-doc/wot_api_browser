# PowerModeController runtime API

- Module: PowerModeController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:24Z
- Symbols: 62
- Resources: 0

## Runtime symbols

### PowerModeController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BigWorld", 
    "IMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "POWER_MODE_STATE", 
    "PowerModeController", 
    "PowerModeState", 
    "ReprInjector", 
    "VEHICLE_UPDATE_INTERVAL", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "clamp01", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "division", 
    "namedtuple", 
    "typing"
  ]
}

### PowerModeController.IMechanicComponent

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

### PowerModeController.IMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "isTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### PowerModeController.IMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.IMechanicState"
}

### PowerModeController.IMechanicStatesComponent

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

### PowerModeController.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.IMechanicStatesComponent"
}

### PowerModeController.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PowerModeController.IMechanicStatesComponent"
}

### PowerModeController.POWER_MODE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "ACTIVE_MODES", 
    "MAX_MODE", 
    "NOT_ACTIVE", 
    "PREPARING", 
    "STATIC_MODES"
  ], 
  "bases": []
}

### PowerModeController.PowerModeController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "DEFAULT_MODE_STATE", 
    "_PowerModeController__updateMechanicState", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "getMechanicState", 
    "onDestroy", 
    "set_stateStatus", 
    "set_timeInfo", 
    "statesEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### PowerModeController.PowerModeController._PowerModeController__updateMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.PowerModeController"
}

### PowerModeController.PowerModeController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.PowerModeController"
}

### PowerModeController.PowerModeController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.PowerModeController"
}

### PowerModeController.PowerModeController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.PowerModeController"
}

### PowerModeController.PowerModeController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.PowerModeController"
}

### PowerModeController.PowerModeController.set_stateStatus

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.PowerModeController"
}

### PowerModeController.PowerModeController.set_timeInfo

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.PowerModeController"
}

### PowerModeController.PowerModeController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PowerModeController.PowerModeController"
}

### PowerModeController.PowerModeController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PowerModeController.PowerModeController"
}

### PowerModeController.PowerModeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "activeProgress", 
    "fromComponentStatus", 
    "isTransition", 
    "progress"
  ], 
  "bases": [
    "PowerModeController.PowerModeState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### PowerModeController.PowerModeState.activeProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PowerModeController.PowerModeState"
}

### PowerModeController.PowerModeState.fromComponentStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.PowerModeState"
}

### PowerModeController.PowerModeState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.PowerModeState"
}

### PowerModeController.PowerModeState.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PowerModeController.PowerModeState"
}

### PowerModeController.ReprInjector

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

### PowerModeController.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.ReprInjector"
}

### PowerModeController.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.ReprInjector"
}

### PowerModeController.VEHICLE_UPDATE_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### PowerModeController.VehicleDynamicComponent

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

### PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleMechanicKey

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

### PowerModeController.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PowerModeController.VehicleMechanicKey"
}

### PowerModeController.VehicleMechanicKeys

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

### PowerModeController.clamp01

- Kind: function
- Signature: (val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### PowerModeController.createMechanicPrefabSpawner

- Kind: function
- Signature: (vehicle, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### PowerModeController.createMechanicStatesEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### PowerModeController.namedtuple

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

- PowerModeController.IMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- PowerModeController.IMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- PowerModeController.IMechanicStatesComponent — DECLARES_METHOD → PowerModeController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- PowerModeController.IMechanicStatesComponent — DECLARES_PROPERTY → PowerModeController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- PowerModeController.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- PowerModeController.IMechanicState — DECLARES_METHOD → PowerModeController.IMechanicState.isTransition (Runtime class dictionary)
- PowerModeController.IMechanicState — INHERITS → __builtin__.object (Runtime class __bases__)
- PowerModeController.PowerModeController — DECLARES_METHOD → PowerModeController.PowerModeController._PowerModeController__updateMechanicState (Runtime class dictionary)
- PowerModeController.PowerModeController — DECLARES_METHOD → PowerModeController.PowerModeController._onAppearanceReady (Runtime class dictionary)
- PowerModeController.PowerModeController — DECLARES_METHOD → PowerModeController.PowerModeController._onComponentAppearanceUpdate (Runtime class dictionary)
- PowerModeController.PowerModeController — DECLARES_METHOD → PowerModeController.PowerModeController.getMechanicState (Runtime class dictionary)
- PowerModeController.PowerModeController — DECLARES_METHOD → PowerModeController.PowerModeController.onDestroy (Runtime class dictionary)
- PowerModeController.PowerModeController — DECLARES_METHOD → PowerModeController.PowerModeController.set_stateStatus (Runtime class dictionary)
- PowerModeController.PowerModeController — DECLARES_METHOD → PowerModeController.PowerModeController.set_timeInfo (Runtime class dictionary)
- PowerModeController.PowerModeController — DECLARES_PROPERTY → PowerModeController.PowerModeController.statesEvents (Runtime property descriptor)
- PowerModeController.PowerModeController — DECLARES_PROPERTY → PowerModeController.PowerModeController.vehicleMechanicKey (Runtime property descriptor)
- PowerModeController.PowerModeController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- PowerModeController.PowerModeController — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- PowerModeController.PowerModeController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- PowerModeController.PowerModeState — DECLARES_METHOD → PowerModeController.PowerModeState.fromComponentStatus (Runtime class dictionary)
- PowerModeController.PowerModeState — DECLARES_METHOD → PowerModeController.PowerModeState.isTransition (Runtime class dictionary)
- PowerModeController.PowerModeState — DECLARES_PROPERTY → PowerModeController.PowerModeState.activeProgress (Runtime property descriptor)
- PowerModeController.PowerModeState — DECLARES_PROPERTY → PowerModeController.PowerModeState.progress (Runtime property descriptor)
- PowerModeController.PowerModeState — INHERITS → PowerModeController.PowerModeState (Runtime class __bases__)
- PowerModeController.PowerModeState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- PowerModeController.ReprInjector — DECLARES_METHOD → PowerModeController.ReprInjector.simple (Runtime class dictionary)
- PowerModeController.ReprInjector — DECLARES_METHOD → PowerModeController.ReprInjector.withParent (Runtime class dictionary)
- PowerModeController.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_METHOD → PowerModeController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent — DECLARES_PROPERTY → PowerModeController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- PowerModeController.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- PowerModeController.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- PowerModeController.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- PowerModeController.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- PowerModeController.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- PowerModeController.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- PowerModeController.VehicleMechanicKey — DECLARES_PROPERTY → PowerModeController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- PowerModeController.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- PowerModeController — IMPORTS → BigWorld (Runtime module namespace reference)
- PowerModeController — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:24Z | runtime_introspection | Read-only REPL inventory: 62 symbols and 65 relationships.
