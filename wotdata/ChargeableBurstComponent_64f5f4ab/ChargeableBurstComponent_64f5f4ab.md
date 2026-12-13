# ChargeableBurstComponent runtime API

- Module: ChargeableBurstComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:21Z
- Symbols: 75
- Resources: 0

## Runtime symbols

### ChargeableBurstComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ChargeableBurstAmmoState", 
    "ChargeableBurstComponent", 
    "ChargeableBurstModeState", 
    "DefaultComponentAmmoState", 
    "IGunMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "IMechanicStatesEvents", 
    "ReprInjector", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createMechanicStatesEvents", 
    "eventHandler", 
    "getVehicleDescrMechanicParams", 
    "namedtuple", 
    "typing"
  ]
}

### ChargeableBurstComponent.ChargeableBurstAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "burstCount", 
    "isBurstActive", 
    "shots"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

### ChargeableBurstComponent.ChargeableBurstAmmoState.burstCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ChargeableBurstComponent.ChargeableBurstAmmoState"
}

### ChargeableBurstComponent.ChargeableBurstAmmoState.isBurstActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ChargeableBurstComponent.ChargeableBurstAmmoState"
}

### ChargeableBurstComponent.ChargeableBurstAmmoState.shots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ChargeableBurstComponent.ChargeableBurstAmmoState"
}

### ChargeableBurstComponent.ChargeableBurstComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "getComponentParams", 
    "getMechanicState", 
    "onCollectAmmoStates", 
    "onDestroy", 
    "set_charges", 
    "set_isBurstActive", 
    "set_shots", 
    "statesEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### ChargeableBurstComponent.ChargeableBurstComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

### ChargeableBurstComponent.ChargeableBurstComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

### ChargeableBurstComponent.ChargeableBurstComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

### ChargeableBurstComponent.ChargeableBurstComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

### ChargeableBurstComponent.ChargeableBurstComponent.getComponentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

### ChargeableBurstComponent.ChargeableBurstComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

### ChargeableBurstComponent.ChargeableBurstComponent.onCollectAmmoStates

- Kind: method
- Signature: (self, ammoStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

### ChargeableBurstComponent.ChargeableBurstComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

### ChargeableBurstComponent.ChargeableBurstComponent.set_charges

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

### ChargeableBurstComponent.ChargeableBurstComponent.set_isBurstActive

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

### ChargeableBurstComponent.ChargeableBurstComponent.set_shots

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

### ChargeableBurstComponent.ChargeableBurstComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

### ChargeableBurstComponent.ChargeableBurstComponent.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

### ChargeableBurstComponent.ChargeableBurstModeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "isTransition"
  ], 
  "bases": [
    "ChargeableBurstComponent.ChargeableBurstModeState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### ChargeableBurstComponent.ChargeableBurstModeState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstModeState"
}

### ChargeableBurstComponent.DefaultComponentAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "canChangeVehicleSetting", 
    "canShootValidation", 
    "getAmmoMode", 
    "getShellReloadTimes", 
    "getShootPossibility", 
    "getShotsAmount", 
    "getSpecialReloadMessage", 
    "isReloadingBlocked"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState"
  ]
}

### ChargeableBurstComponent.DefaultComponentAmmoState.canChangeVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.DefaultComponentAmmoState"
}

### ChargeableBurstComponent.DefaultComponentAmmoState.canShootValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.DefaultComponentAmmoState"
}

### ChargeableBurstComponent.DefaultComponentAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.DefaultComponentAmmoState"
}

### ChargeableBurstComponent.DefaultComponentAmmoState.getShellReloadTimes

- Kind: method
- Signature: (self, currShell, shellChangeTime, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.DefaultComponentAmmoState"
}

### ChargeableBurstComponent.DefaultComponentAmmoState.getShootPossibility

- Kind: method
- Signature: (self, currentShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.DefaultComponentAmmoState"
}

### ChargeableBurstComponent.DefaultComponentAmmoState.getShotsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.DefaultComponentAmmoState"
}

### ChargeableBurstComponent.DefaultComponentAmmoState.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.DefaultComponentAmmoState"
}

### ChargeableBurstComponent.DefaultComponentAmmoState.isReloadingBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.DefaultComponentAmmoState"
}

### ChargeableBurstComponent.IGunMechanicComponent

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

### ChargeableBurstComponent.IMechanicState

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

### ChargeableBurstComponent.IMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.IMechanicState"
}

### ChargeableBurstComponent.IMechanicStatesComponent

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

### ChargeableBurstComponent.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.IMechanicStatesComponent"
}

### ChargeableBurstComponent.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ChargeableBurstComponent.IMechanicStatesComponent"
}

### ChargeableBurstComponent.IMechanicStatesEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic"
  ]
}

### ChargeableBurstComponent.ReprInjector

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

### ChargeableBurstComponent.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.ReprInjector"
}

### ChargeableBurstComponent.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.ReprInjector"
}

### ChargeableBurstComponent.VehicleDynamicComponent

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

### ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

### ChargeableBurstComponent.VehicleMechanicKey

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

### ChargeableBurstComponent.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ChargeableBurstComponent.VehicleMechanicKey"
}

### ChargeableBurstComponent.VehicleMechanicKeys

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

### ChargeableBurstComponent.createMechanicStatesEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ChargeableBurstComponent.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ChargeableBurstComponent.getVehicleDescrMechanicParams

- Kind: function
- Signature: (vehicleDescriptor, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ChargeableBurstComponent.namedtuple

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

- ChargeableBurstComponent.ChargeableBurstAmmoState — DECLARES_PROPERTY → ChargeableBurstComponent.ChargeableBurstAmmoState.burstCount (Runtime property descriptor)
- ChargeableBurstComponent.ChargeableBurstAmmoState — DECLARES_PROPERTY → ChargeableBurstComponent.ChargeableBurstAmmoState.isBurstActive (Runtime property descriptor)
- ChargeableBurstComponent.ChargeableBurstAmmoState — DECLARES_PROPERTY → ChargeableBurstComponent.ChargeableBurstAmmoState.shots (Runtime property descriptor)
- ChargeableBurstComponent.ChargeableBurstAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- ChargeableBurstComponent.ChargeableBurstComponent — DECLARES_METHOD → ChargeableBurstComponent.ChargeableBurstComponent._collectComponentParams (Runtime class dictionary)
- ChargeableBurstComponent.ChargeableBurstComponent — DECLARES_METHOD → ChargeableBurstComponent.ChargeableBurstComponent._onAppearanceReady (Runtime class dictionary)
- ChargeableBurstComponent.ChargeableBurstComponent — DECLARES_METHOD → ChargeableBurstComponent.ChargeableBurstComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- ChargeableBurstComponent.ChargeableBurstComponent — DECLARES_METHOD → ChargeableBurstComponent.ChargeableBurstComponent._onComponentAvatarUpdate (Runtime class dictionary)
- ChargeableBurstComponent.ChargeableBurstComponent — DECLARES_METHOD → ChargeableBurstComponent.ChargeableBurstComponent.getComponentParams (Runtime class dictionary)
- ChargeableBurstComponent.ChargeableBurstComponent — DECLARES_METHOD → ChargeableBurstComponent.ChargeableBurstComponent.getMechanicState (Runtime class dictionary)
- ChargeableBurstComponent.ChargeableBurstComponent — DECLARES_METHOD → ChargeableBurstComponent.ChargeableBurstComponent.onCollectAmmoStates (Runtime class dictionary)
- ChargeableBurstComponent.ChargeableBurstComponent — DECLARES_METHOD → ChargeableBurstComponent.ChargeableBurstComponent.onDestroy (Runtime class dictionary)
- ChargeableBurstComponent.ChargeableBurstComponent — DECLARES_METHOD → ChargeableBurstComponent.ChargeableBurstComponent.set_charges (Runtime class dictionary)
- ChargeableBurstComponent.ChargeableBurstComponent — DECLARES_METHOD → ChargeableBurstComponent.ChargeableBurstComponent.set_isBurstActive (Runtime class dictionary)
- ChargeableBurstComponent.ChargeableBurstComponent — DECLARES_METHOD → ChargeableBurstComponent.ChargeableBurstComponent.set_shots (Runtime class dictionary)
- ChargeableBurstComponent.ChargeableBurstComponent — DECLARES_PROPERTY → ChargeableBurstComponent.ChargeableBurstComponent.statesEvents (Runtime property descriptor)
- ChargeableBurstComponent.ChargeableBurstComponent — DECLARES_PROPERTY → ChargeableBurstComponent.ChargeableBurstComponent.vehicleMechanicKey (Runtime property descriptor)
- ChargeableBurstComponent.ChargeableBurstComponent — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- ChargeableBurstComponent.ChargeableBurstComponent — INHERITS → vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent (Runtime class __bases__)
- ChargeableBurstComponent.ChargeableBurstComponent — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- ChargeableBurstComponent.ChargeableBurstModeState — DECLARES_METHOD → ChargeableBurstComponent.ChargeableBurstModeState.isTransition (Runtime class dictionary)
- ChargeableBurstComponent.ChargeableBurstModeState — INHERITS → ChargeableBurstComponent.ChargeableBurstModeState (Runtime class __bases__)
- ChargeableBurstComponent.ChargeableBurstModeState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- ChargeableBurstComponent.DefaultComponentAmmoState — DECLARES_METHOD → ChargeableBurstComponent.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- ChargeableBurstComponent.DefaultComponentAmmoState — DECLARES_METHOD → ChargeableBurstComponent.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- ChargeableBurstComponent.DefaultComponentAmmoState — DECLARES_METHOD → ChargeableBurstComponent.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- ChargeableBurstComponent.DefaultComponentAmmoState — DECLARES_METHOD → ChargeableBurstComponent.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- ChargeableBurstComponent.DefaultComponentAmmoState — DECLARES_METHOD → ChargeableBurstComponent.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- ChargeableBurstComponent.DefaultComponentAmmoState — DECLARES_METHOD → ChargeableBurstComponent.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- ChargeableBurstComponent.DefaultComponentAmmoState — DECLARES_METHOD → ChargeableBurstComponent.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- ChargeableBurstComponent.DefaultComponentAmmoState — DECLARES_METHOD → ChargeableBurstComponent.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- ChargeableBurstComponent.DefaultComponentAmmoState — INHERITS → gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- ChargeableBurstComponent.IGunMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- ChargeableBurstComponent.IGunMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- ChargeableBurstComponent.IMechanicStatesComponent — DECLARES_METHOD → ChargeableBurstComponent.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- ChargeableBurstComponent.IMechanicStatesComponent — DECLARES_PROPERTY → ChargeableBurstComponent.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- ChargeableBurstComponent.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- ChargeableBurstComponent.IMechanicStatesEvents — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- ChargeableBurstComponent.IMechanicStatesEvents — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic (Runtime class __bases__)
- ChargeableBurstComponent.IMechanicState — DECLARES_METHOD → ChargeableBurstComponent.IMechanicState.isTransition (Runtime class dictionary)
- ChargeableBurstComponent.IMechanicState — INHERITS → __builtin__.object (Runtime class __bases__)
- ChargeableBurstComponent.ReprInjector — DECLARES_METHOD → ChargeableBurstComponent.ReprInjector.simple (Runtime class dictionary)
- ChargeableBurstComponent.ReprInjector — DECLARES_METHOD → ChargeableBurstComponent.ReprInjector.withParent (Runtime class dictionary)
- ChargeableBurstComponent.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_METHOD → ChargeableBurstComponent.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent — DECLARES_PROPERTY → ChargeableBurstComponent.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- ChargeableBurstComponent.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ChargeableBurstComponent.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- ChargeableBurstComponent.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- ChargeableBurstComponent.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- ChargeableBurstComponent.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- ChargeableBurstComponent.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- ChargeableBurstComponent.VehicleMechanicKey — DECLARES_PROPERTY → ChargeableBurstComponent.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- ChargeableBurstComponent.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- ChargeableBurstComponent — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:32Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 80 relationships.
