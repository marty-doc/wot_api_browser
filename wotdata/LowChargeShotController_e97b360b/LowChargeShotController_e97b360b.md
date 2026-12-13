# LowChargeShotController runtime API

- Module: LowChargeShotController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:49Z
- Symbols: 81
- Resources: 0

## Runtime symbols

### LowChargeShotController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "BigWorld", 
    "DEFAULT_MECHANIC_STATE", 
    "IGunMechanicComponent", 
    "IMechanicStatesComponent", 
    "LowChargeShotAmmoState", 
    "LowChargeShotController", 
    "LowChargeShotMechanicState", 
    "LowChargeShotReloadingState", 
    "LowChargeShotUILogging", 
    "ReprInjector", 
    "ShotParams", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "almostEqual", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "eventHandler", 
    "getShotPredictionWindow", 
    "getVehicleDescrMechanicParams", 
    "ifObservedVehicle", 
    "typing"
  ]
}

### LowChargeShotController.DEFAULT_MECHANIC_STATE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState"
}

### LowChargeShotController.IGunMechanicComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleGunSlotComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

### LowChargeShotController.IMechanicStatesComponent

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

### LowChargeShotController.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.IMechanicStatesComponent"
}

### LowChargeShotController.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LowChargeShotController.IMechanicStatesComponent"
}

### LowChargeShotController.LowChargeShotAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "canShootValidation", 
    "getAmmoMode", 
    "getShootPossibility"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

### LowChargeShotController.LowChargeShotAmmoState.canShootValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotAmmoState"
}

### LowChargeShotController.LowChargeShotAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotAmmoState"
}

### LowChargeShotController.LowChargeShotAmmoState.getShootPossibility

- Kind: method
- Signature: (self, currentShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotAmmoState"
}

### LowChargeShotController.LowChargeShotController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_LowChargeShotController__updateMechanicState", 
    "_LowChargeShotController__updateVehicleGunReloadTime", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "getComponentParams", 
    "getMechanicState", 
    "onCollectAmmoStates", 
    "onCollectShotParams", 
    "onDestroy", 
    "onObserverVehicleDataUpdated", 
    "set_stateStatus", 
    "statesEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### LowChargeShotController.LowChargeShotController._LowChargeShotController__updateMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

### LowChargeShotController.LowChargeShotController._LowChargeShotController__updateVehicleGunReloadTime

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

### LowChargeShotController.LowChargeShotController._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

### LowChargeShotController.LowChargeShotController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

### LowChargeShotController.LowChargeShotController._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

### LowChargeShotController.LowChargeShotController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

### LowChargeShotController.LowChargeShotController._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

### LowChargeShotController.LowChargeShotController.getComponentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

### LowChargeShotController.LowChargeShotController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

### LowChargeShotController.LowChargeShotController.onCollectAmmoStates

- Kind: method
- Signature: (self, ammoStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

### LowChargeShotController.LowChargeShotController.onCollectShotParams

- Kind: method
- Signature: (self, shotParamsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

### LowChargeShotController.LowChargeShotController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

### LowChargeShotController.LowChargeShotController.onObserverVehicleDataUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

### LowChargeShotController.LowChargeShotController.set_stateStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

### LowChargeShotController.LowChargeShotController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

### LowChargeShotController.LowChargeShotController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

### LowChargeShotController.LowChargeShotMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "calculateTimeLeft", 
    "duration", 
    "fromComponentStatus", 
    "isTransition"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### LowChargeShotController.LowChargeShotMechanicState.calculateTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotMechanicState"
}

### LowChargeShotController.LowChargeShotMechanicState.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LowChargeShotController.LowChargeShotMechanicState"
}

### LowChargeShotController.LowChargeShotMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, status, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotMechanicState"
}

### LowChargeShotController.LowChargeShotMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotMechanicState"
}

### LowChargeShotController.LowChargeShotReloadingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALMOST_FINISHED", 
    "EMPTY", 
    "FULL_CHARGE", 
    "INITIAL_RELOAD", 
    "LOW_CHARGE", 
    "NONE", 
    "QUICK_RELOAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### LowChargeShotController.LowChargeShotUILogging

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_LowChargeShotUILogging__onShotBlocked", 
    "_LowChargeShotUILogging__sessionProvider", 
    "onEventsContainerDestroy", 
    "onStatePrepared", 
    "onStateTransition", 
    "subscribe"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### LowChargeShotController.LowChargeShotUILogging._LowChargeShotUILogging__onShotBlocked

- Kind: method
- Signature: (self, error)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotUILogging"
}

### LowChargeShotController.LowChargeShotUILogging.onEventsContainerDestroy

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotUILogging"
}

### LowChargeShotController.LowChargeShotUILogging.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotUILogging"
}

### LowChargeShotController.LowChargeShotUILogging.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotUILogging"
}

### LowChargeShotController.LowChargeShotUILogging.subscribe

- Kind: method
- Signature: (self, mechanicComponent, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.LowChargeShotUILogging"
}

### LowChargeShotController.ReprInjector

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

### LowChargeShotController.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.ReprInjector"
}

### LowChargeShotController.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.ReprInjector"
}

### LowChargeShotController.ShotParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "gunIndexDelayed", 
    "predictShooting", 
    "shellKindIdx", 
    "sourceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### LowChargeShotController.VehicleDynamicComponent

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

### LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleMechanicKey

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

### LowChargeShotController.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LowChargeShotController.VehicleMechanicKey"
}

### LowChargeShotController.VehicleMechanicKeys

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

### LowChargeShotController.almostEqual

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### LowChargeShotController.createMechanicPrefabSpawner

- Kind: function
- Signature: (vehicle, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### LowChargeShotController.createMechanicStatesEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### LowChargeShotController.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### LowChargeShotController.getShotPredictionWindow

- Kind: function
- Signature: (roundTripTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### LowChargeShotController.getVehicleDescrMechanicParams

- Kind: function
- Signature: (vehicleDescriptor, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### LowChargeShotController.ifObservedVehicle

- Kind: function
- Signature: (method)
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

- LowChargeShotController.IGunMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- LowChargeShotController.IGunMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- LowChargeShotController.IMechanicStatesComponent — DECLARES_METHOD → LowChargeShotController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- LowChargeShotController.IMechanicStatesComponent — DECLARES_PROPERTY → LowChargeShotController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- LowChargeShotController.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- LowChargeShotController.LowChargeShotAmmoState — DECLARES_METHOD → LowChargeShotController.LowChargeShotAmmoState.canShootValidation (Runtime class dictionary)
- LowChargeShotController.LowChargeShotAmmoState — DECLARES_METHOD → LowChargeShotController.LowChargeShotAmmoState.getAmmoMode (Runtime class dictionary)
- LowChargeShotController.LowChargeShotAmmoState — DECLARES_METHOD → LowChargeShotController.LowChargeShotAmmoState.getShootPossibility (Runtime class dictionary)
- LowChargeShotController.LowChargeShotAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- LowChargeShotController.LowChargeShotController — DECLARES_METHOD → LowChargeShotController.LowChargeShotController._LowChargeShotController__updateMechanicState (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController — DECLARES_METHOD → LowChargeShotController.LowChargeShotController._LowChargeShotController__updateVehicleGunReloadTime (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController — DECLARES_METHOD → LowChargeShotController.LowChargeShotController._collectComponentParams (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController — DECLARES_METHOD → LowChargeShotController.LowChargeShotController._onAppearanceReady (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController — DECLARES_METHOD → LowChargeShotController.LowChargeShotController._onAvatarReady (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController — DECLARES_METHOD → LowChargeShotController.LowChargeShotController._onComponentAppearanceUpdate (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController — DECLARES_METHOD → LowChargeShotController.LowChargeShotController._onComponentAvatarUpdate (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController — DECLARES_METHOD → LowChargeShotController.LowChargeShotController.getComponentParams (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController — DECLARES_METHOD → LowChargeShotController.LowChargeShotController.getMechanicState (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController — DECLARES_METHOD → LowChargeShotController.LowChargeShotController.onCollectAmmoStates (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController — DECLARES_METHOD → LowChargeShotController.LowChargeShotController.onCollectShotParams (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController — DECLARES_METHOD → LowChargeShotController.LowChargeShotController.onDestroy (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController — DECLARES_METHOD → LowChargeShotController.LowChargeShotController.onObserverVehicleDataUpdated (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController — DECLARES_METHOD → LowChargeShotController.LowChargeShotController.set_stateStatus (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController — DECLARES_PROPERTY → LowChargeShotController.LowChargeShotController.statesEvents (Runtime property descriptor)
- LowChargeShotController.LowChargeShotController — DECLARES_PROPERTY → LowChargeShotController.LowChargeShotController.vehicleMechanicKey (Runtime property descriptor)
- LowChargeShotController.LowChargeShotController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- LowChargeShotController.LowChargeShotController — INHERITS → vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent (Runtime class __bases__)
- LowChargeShotController.LowChargeShotController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- LowChargeShotController.LowChargeShotMechanicState — DECLARES_METHOD → LowChargeShotController.LowChargeShotMechanicState.calculateTimeLeft (Runtime class dictionary)
- LowChargeShotController.LowChargeShotMechanicState — DECLARES_METHOD → LowChargeShotController.LowChargeShotMechanicState.fromComponentStatus (Runtime class dictionary)
- LowChargeShotController.LowChargeShotMechanicState — DECLARES_METHOD → LowChargeShotController.LowChargeShotMechanicState.isTransition (Runtime class dictionary)
- LowChargeShotController.LowChargeShotMechanicState — DECLARES_PROPERTY → LowChargeShotController.LowChargeShotMechanicState.duration (Runtime property descriptor)
- LowChargeShotController.LowChargeShotMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState (Runtime class __bases__)
- LowChargeShotController.LowChargeShotMechanicState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- LowChargeShotController.LowChargeShotReloadingState — INHERITS → __builtin__.object (Runtime class __bases__)
- LowChargeShotController.LowChargeShotUILogging — DECLARES_METHOD → LowChargeShotController.LowChargeShotUILogging._LowChargeShotUILogging__onShotBlocked (Runtime class dictionary)
- LowChargeShotController.LowChargeShotUILogging — DECLARES_METHOD → LowChargeShotController.LowChargeShotUILogging.onEventsContainerDestroy (Runtime class dictionary)
- LowChargeShotController.LowChargeShotUILogging — DECLARES_METHOD → LowChargeShotController.LowChargeShotUILogging.onStatePrepared (Runtime class dictionary)
- LowChargeShotController.LowChargeShotUILogging — DECLARES_METHOD → LowChargeShotController.LowChargeShotUILogging.onStateTransition (Runtime class dictionary)
- LowChargeShotController.LowChargeShotUILogging — DECLARES_METHOD → LowChargeShotController.LowChargeShotUILogging.subscribe (Runtime class dictionary)
- LowChargeShotController.LowChargeShotUILogging — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- LowChargeShotController.LowChargeShotUILogging — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- LowChargeShotController.ReprInjector — DECLARES_METHOD → LowChargeShotController.ReprInjector.simple (Runtime class dictionary)
- LowChargeShotController.ReprInjector — DECLARES_METHOD → LowChargeShotController.ReprInjector.withParent (Runtime class dictionary)
- LowChargeShotController.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- LowChargeShotController.ShotParams — INHERITS → __builtin__.object (Runtime class __bases__)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_METHOD → LowChargeShotController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent — DECLARES_PROPERTY → LowChargeShotController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- LowChargeShotController.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LowChargeShotController.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- LowChargeShotController.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- LowChargeShotController.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- LowChargeShotController.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- LowChargeShotController.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- LowChargeShotController.VehicleMechanicKey — DECLARES_PROPERTY → LowChargeShotController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- LowChargeShotController.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- LowChargeShotController — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState (Instance found in module global namespace)
- LowChargeShotController — IMPORTS → BigWorld (Runtime module namespace reference)
- LowChargeShotController — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:49Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 84 relationships.
