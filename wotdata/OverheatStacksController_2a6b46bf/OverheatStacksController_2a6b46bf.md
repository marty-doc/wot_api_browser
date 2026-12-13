# OverheatStacksController runtime API

- Module: OverheatStacksController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:10Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### OverheatStacksController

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
    "OverheatStacksController", 
    "OverheatStacksState", 
    "ReprInjector", 
    "STATE", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "_LOG_OVERHEAT_STACKS_DEBUG", 
    "absolute_import", 
    "clamp", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "division", 
    "getVehicleDescrMechanicParams", 
    "typing"
  ]
}

### OverheatStacksController.IMechanicComponent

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

### OverheatStacksController.IMechanicState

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

### OverheatStacksController.IMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.IMechanicState"
}

### OverheatStacksController.IMechanicStatesComponent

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

### OverheatStacksController.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.IMechanicStatesComponent"
}

### OverheatStacksController.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatStacksController.IMechanicStatesComponent"
}

### OverheatStacksController.OverheatStacksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "getComponentParams", 
    "getMechanicState", 
    "onDestroy", 
    "set_curLevel", 
    "set_delayTimerElapsed", 
    "set_gainState", 
    "set_timeElapsed", 
    "set_timeNextGain", 
    "statesEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### OverheatStacksController.OverheatStacksController._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

### OverheatStacksController.OverheatStacksController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

### OverheatStacksController.OverheatStacksController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

### OverheatStacksController.OverheatStacksController.getComponentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

### OverheatStacksController.OverheatStacksController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

### OverheatStacksController.OverheatStacksController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

### OverheatStacksController.OverheatStacksController.set_curLevel

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

### OverheatStacksController.OverheatStacksController.set_delayTimerElapsed

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

### OverheatStacksController.OverheatStacksController.set_gainState

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

### OverheatStacksController.OverheatStacksController.set_timeElapsed

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

### OverheatStacksController.OverheatStacksController.set_timeNextGain

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

### OverheatStacksController.OverheatStacksController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

### OverheatStacksController.OverheatStacksController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

### OverheatStacksController.OverheatStacksState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "delayTimerProgress", 
    "fromComponentStatus", 
    "isTransition", 
    "progress"
  ], 
  "bases": [
    "OverheatStacksController.OverheatStacksState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### OverheatStacksController.OverheatStacksState.delayTimerProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatStacksController.OverheatStacksState"
}

### OverheatStacksController.OverheatStacksState.fromComponentStatus

- Kind: method
- Signature: (cls, curLevel, gainState, timeElapsed, delayTimerElapsed, timeNextGain, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.OverheatStacksState"
}

### OverheatStacksController.OverheatStacksState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.OverheatStacksState"
}

### OverheatStacksController.OverheatStacksState.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatStacksController.OverheatStacksState"
}

### OverheatStacksController.ReprInjector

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

### OverheatStacksController.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.ReprInjector"
}

### OverheatStacksController.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.ReprInjector"
}

### OverheatStacksController.STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "CHARGE_MAX", 
    "CHARGE_MIN", 
    "DT_GAIN", 
    "DT_LOOSE", 
    "DT_PROGRESS_FULL", 
    "DT_PROGRESS_ZERO", 
    "NO_SHELL_IN_CHAMBER", 
    "NULL_STATE", 
    "STACK_GAIN", 
    "STACK_LOOSE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### OverheatStacksController.VehicleDynamicComponent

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

### OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleMechanicKey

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

### OverheatStacksController.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatStacksController.VehicleMechanicKey"
}

### OverheatStacksController.VehicleMechanicKeys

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

### OverheatStacksController._LOG_OVERHEAT_STACKS_DEBUG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### OverheatStacksController.clamp

- Kind: function
- Signature: (minVal, maxVal, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### OverheatStacksController.createMechanicPrefabSpawner

- Kind: function
- Signature: (vehicle, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### OverheatStacksController.createMechanicStatesEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### OverheatStacksController.getVehicleDescrMechanicParams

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

- OverheatStacksController.IMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- OverheatStacksController.IMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- OverheatStacksController.IMechanicStatesComponent — DECLARES_METHOD → OverheatStacksController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- OverheatStacksController.IMechanicStatesComponent — DECLARES_PROPERTY → OverheatStacksController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- OverheatStacksController.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- OverheatStacksController.IMechanicState — DECLARES_METHOD → OverheatStacksController.IMechanicState.isTransition (Runtime class dictionary)
- OverheatStacksController.IMechanicState — INHERITS → __builtin__.object (Runtime class __bases__)
- OverheatStacksController.OverheatStacksController — DECLARES_METHOD → OverheatStacksController.OverheatStacksController._collectComponentParams (Runtime class dictionary)
- OverheatStacksController.OverheatStacksController — DECLARES_METHOD → OverheatStacksController.OverheatStacksController._onAppearanceReady (Runtime class dictionary)
- OverheatStacksController.OverheatStacksController — DECLARES_METHOD → OverheatStacksController.OverheatStacksController._onComponentAppearanceUpdate (Runtime class dictionary)
- OverheatStacksController.OverheatStacksController — DECLARES_METHOD → OverheatStacksController.OverheatStacksController.getComponentParams (Runtime class dictionary)
- OverheatStacksController.OverheatStacksController — DECLARES_METHOD → OverheatStacksController.OverheatStacksController.getMechanicState (Runtime class dictionary)
- OverheatStacksController.OverheatStacksController — DECLARES_METHOD → OverheatStacksController.OverheatStacksController.onDestroy (Runtime class dictionary)
- OverheatStacksController.OverheatStacksController — DECLARES_METHOD → OverheatStacksController.OverheatStacksController.set_curLevel (Runtime class dictionary)
- OverheatStacksController.OverheatStacksController — DECLARES_METHOD → OverheatStacksController.OverheatStacksController.set_delayTimerElapsed (Runtime class dictionary)
- OverheatStacksController.OverheatStacksController — DECLARES_METHOD → OverheatStacksController.OverheatStacksController.set_gainState (Runtime class dictionary)
- OverheatStacksController.OverheatStacksController — DECLARES_METHOD → OverheatStacksController.OverheatStacksController.set_timeElapsed (Runtime class dictionary)
- OverheatStacksController.OverheatStacksController — DECLARES_METHOD → OverheatStacksController.OverheatStacksController.set_timeNextGain (Runtime class dictionary)
- OverheatStacksController.OverheatStacksController — DECLARES_PROPERTY → OverheatStacksController.OverheatStacksController.statesEvents (Runtime property descriptor)
- OverheatStacksController.OverheatStacksController — DECLARES_PROPERTY → OverheatStacksController.OverheatStacksController.vehicleMechanicKey (Runtime property descriptor)
- OverheatStacksController.OverheatStacksController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- OverheatStacksController.OverheatStacksController — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- OverheatStacksController.OverheatStacksController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- OverheatStacksController.OverheatStacksState — DECLARES_METHOD → OverheatStacksController.OverheatStacksState.fromComponentStatus (Runtime class dictionary)
- OverheatStacksController.OverheatStacksState — DECLARES_METHOD → OverheatStacksController.OverheatStacksState.isTransition (Runtime class dictionary)
- OverheatStacksController.OverheatStacksState — DECLARES_PROPERTY → OverheatStacksController.OverheatStacksState.delayTimerProgress (Runtime property descriptor)
- OverheatStacksController.OverheatStacksState — DECLARES_PROPERTY → OverheatStacksController.OverheatStacksState.progress (Runtime property descriptor)
- OverheatStacksController.OverheatStacksState — INHERITS → OverheatStacksController.OverheatStacksState (Runtime class __bases__)
- OverheatStacksController.OverheatStacksState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- OverheatStacksController.ReprInjector — DECLARES_METHOD → OverheatStacksController.ReprInjector.simple (Runtime class dictionary)
- OverheatStacksController.ReprInjector — DECLARES_METHOD → OverheatStacksController.ReprInjector.withParent (Runtime class dictionary)
- OverheatStacksController.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- OverheatStacksController.STATE — INHERITS → enum.IntEnum (Runtime class __bases__)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_METHOD → OverheatStacksController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent — DECLARES_PROPERTY → OverheatStacksController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- OverheatStacksController.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- OverheatStacksController.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- OverheatStacksController.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- OverheatStacksController.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- OverheatStacksController.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- OverheatStacksController.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- OverheatStacksController.VehicleMechanicKey — DECLARES_PROPERTY → OverheatStacksController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- OverheatStacksController.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- OverheatStacksController — IMPORTS → BigWorld (Runtime module namespace reference)
- OverheatStacksController — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:10Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 70 relationships.
