# OverheatGunComponent runtime API

- Module: OverheatGunComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:10Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### OverheatGunComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "DEFAULT_OVERHEAT_COMPONENT_PARAMS", 
    "DEFAULT_OVERHEAT_MECHANIC_STATE", 
    "IGunMechanicComponent", 
    "IMechanicStatesComponent", 
    "OverheatGunAmmoState", 
    "OverheatGunComponent", 
    "OverheatGunComponentParams", 
    "OverheatGunMechanicState", 
    "ReprInjector", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "eventHandler", 
    "getVehicleDescrMechanicParams", 
    "typing"
  ]
}

### OverheatGunComponent.DEFAULT_OVERHEAT_COMPONENT_PARAMS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_OverheatGunComponentParams__overheatOffPercent", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_OverheatGunComponentParams__overheatOffThreshold", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_OverheatGunComponentParams__overheatWarnPercent", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams"
}

### OverheatGunComponent.DEFAULT_OVERHEAT_MECHANIC_STATE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_OverheatGunMechanicState__params", 
      "type": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams"
    }, 
    {
      "name": "_OverheatGunMechanicState__overheatState", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState"
}

### OverheatGunComponent.IGunMechanicComponent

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

### OverheatGunComponent.IMechanicStatesComponent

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

### OverheatGunComponent.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.IMechanicStatesComponent"
}

### OverheatGunComponent.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatGunComponent.IMechanicStatesComponent"
}

### OverheatGunComponent.OverheatGunAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_OverheatGunAmmoState__sessionProvider", 
    "canShootValidation", 
    "getSpecialReloadMessage"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

### OverheatGunComponent.OverheatGunAmmoState.canShootValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.OverheatGunAmmoState"
}

### OverheatGunComponent.OverheatGunAmmoState.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.OverheatGunAmmoState"
}

### OverheatGunComponent.OverheatGunComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_OverheatGunComponent__updateMechanicState", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "getComponentParams", 
    "getMechanicState", 
    "onCollectAmmoStates", 
    "onDestroy", 
    "set_state", 
    "statesEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### OverheatGunComponent.OverheatGunComponent._OverheatGunComponent__updateMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

### OverheatGunComponent.OverheatGunComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

### OverheatGunComponent.OverheatGunComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

### OverheatGunComponent.OverheatGunComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

### OverheatGunComponent.OverheatGunComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

### OverheatGunComponent.OverheatGunComponent.getComponentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

### OverheatGunComponent.OverheatGunComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

### OverheatGunComponent.OverheatGunComponent.onCollectAmmoStates

- Kind: method
- Signature: (self, ammoStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

### OverheatGunComponent.OverheatGunComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

### OverheatGunComponent.OverheatGunComponent.set_state

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

### OverheatGunComponent.OverheatGunComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

### OverheatGunComponent.OverheatGunComponent.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

### OverheatGunComponent.OverheatGunComponentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "fromMechanicParams", 
    "overheatOffPercent", 
    "overheatOffThreshold", 
    "overheatWarnPercent"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams"
  ]
}

### OverheatGunComponent.OverheatGunComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.OverheatGunComponentParams"
}

### OverheatGunComponent.OverheatGunComponentParams.overheatOffPercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatGunComponent.OverheatGunComponentParams"
}

### OverheatGunComponent.OverheatGunComponentParams.overheatOffThreshold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatGunComponent.OverheatGunComponentParams"
}

### OverheatGunComponent.OverheatGunComponentParams.overheatWarnPercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatGunComponent.OverheatGunComponentParams"
}

### OverheatGunComponent.OverheatGunMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "fromComponentStatus", 
    "isOverheated", 
    "isTransition", 
    "overheatState", 
    "overheatTimeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState"
  ]
}

### OverheatGunComponent.OverheatGunMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, overheatState, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.OverheatGunMechanicState"
}

### OverheatGunComponent.OverheatGunMechanicState.isOverheated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatGunComponent.OverheatGunMechanicState"
}

### OverheatGunComponent.OverheatGunMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.OverheatGunMechanicState"
}

### OverheatGunComponent.OverheatGunMechanicState.overheatState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatGunComponent.OverheatGunMechanicState"
}

### OverheatGunComponent.OverheatGunMechanicState.overheatTimeLeft

- Kind: method
- Signature: (self, temperatureGunState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.OverheatGunMechanicState"
}

### OverheatGunComponent.ReprInjector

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

### OverheatGunComponent.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.ReprInjector"
}

### OverheatGunComponent.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.ReprInjector"
}

### OverheatGunComponent.VehicleDynamicComponent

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

### OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

### OverheatGunComponent.VehicleMechanicKey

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

### OverheatGunComponent.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatGunComponent.VehicleMechanicKey"
}

### OverheatGunComponent.VehicleMechanicKeys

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

### OverheatGunComponent.createMechanicPrefabSpawner

- Kind: function
- Signature: (vehicle, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### OverheatGunComponent.createMechanicStatesEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### OverheatGunComponent.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### OverheatGunComponent.getVehicleDescrMechanicParams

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

- OverheatGunComponent.IGunMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- OverheatGunComponent.IGunMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- OverheatGunComponent.IMechanicStatesComponent — DECLARES_METHOD → OverheatGunComponent.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- OverheatGunComponent.IMechanicStatesComponent — DECLARES_PROPERTY → OverheatGunComponent.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- OverheatGunComponent.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- OverheatGunComponent.OverheatGunAmmoState — DECLARES_METHOD → OverheatGunComponent.OverheatGunAmmoState.canShootValidation (Runtime class dictionary)
- OverheatGunComponent.OverheatGunAmmoState — DECLARES_METHOD → OverheatGunComponent.OverheatGunAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- OverheatGunComponent.OverheatGunAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- OverheatGunComponent.OverheatGunComponentParams — DECLARES_METHOD → OverheatGunComponent.OverheatGunComponentParams.fromMechanicParams (Runtime class dictionary)
- OverheatGunComponent.OverheatGunComponentParams — DECLARES_PROPERTY → OverheatGunComponent.OverheatGunComponentParams.overheatOffPercent (Runtime property descriptor)
- OverheatGunComponent.OverheatGunComponentParams — DECLARES_PROPERTY → OverheatGunComponent.OverheatGunComponentParams.overheatOffThreshold (Runtime property descriptor)
- OverheatGunComponent.OverheatGunComponentParams — DECLARES_PROPERTY → OverheatGunComponent.OverheatGunComponentParams.overheatWarnPercent (Runtime property descriptor)
- OverheatGunComponent.OverheatGunComponentParams — INHERITS → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams (Runtime class __bases__)
- OverheatGunComponent.OverheatGunComponent — DECLARES_METHOD → OverheatGunComponent.OverheatGunComponent._OverheatGunComponent__updateMechanicState (Runtime class dictionary)
- OverheatGunComponent.OverheatGunComponent — DECLARES_METHOD → OverheatGunComponent.OverheatGunComponent._collectComponentParams (Runtime class dictionary)
- OverheatGunComponent.OverheatGunComponent — DECLARES_METHOD → OverheatGunComponent.OverheatGunComponent._onAppearanceReady (Runtime class dictionary)
- OverheatGunComponent.OverheatGunComponent — DECLARES_METHOD → OverheatGunComponent.OverheatGunComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- OverheatGunComponent.OverheatGunComponent — DECLARES_METHOD → OverheatGunComponent.OverheatGunComponent._onComponentAvatarUpdate (Runtime class dictionary)
- OverheatGunComponent.OverheatGunComponent — DECLARES_METHOD → OverheatGunComponent.OverheatGunComponent.getComponentParams (Runtime class dictionary)
- OverheatGunComponent.OverheatGunComponent — DECLARES_METHOD → OverheatGunComponent.OverheatGunComponent.getMechanicState (Runtime class dictionary)
- OverheatGunComponent.OverheatGunComponent — DECLARES_METHOD → OverheatGunComponent.OverheatGunComponent.onCollectAmmoStates (Runtime class dictionary)
- OverheatGunComponent.OverheatGunComponent — DECLARES_METHOD → OverheatGunComponent.OverheatGunComponent.onDestroy (Runtime class dictionary)
- OverheatGunComponent.OverheatGunComponent — DECLARES_METHOD → OverheatGunComponent.OverheatGunComponent.set_state (Runtime class dictionary)
- OverheatGunComponent.OverheatGunComponent — DECLARES_PROPERTY → OverheatGunComponent.OverheatGunComponent.statesEvents (Runtime property descriptor)
- OverheatGunComponent.OverheatGunComponent — DECLARES_PROPERTY → OverheatGunComponent.OverheatGunComponent.vehicleMechanicKey (Runtime property descriptor)
- OverheatGunComponent.OverheatGunComponent — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- OverheatGunComponent.OverheatGunComponent — INHERITS → vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent (Runtime class __bases__)
- OverheatGunComponent.OverheatGunComponent — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- OverheatGunComponent.OverheatGunMechanicState — DECLARES_METHOD → OverheatGunComponent.OverheatGunMechanicState.fromComponentStatus (Runtime class dictionary)
- OverheatGunComponent.OverheatGunMechanicState — DECLARES_METHOD → OverheatGunComponent.OverheatGunMechanicState.isTransition (Runtime class dictionary)
- OverheatGunComponent.OverheatGunMechanicState — DECLARES_METHOD → OverheatGunComponent.OverheatGunMechanicState.overheatTimeLeft (Runtime class dictionary)
- OverheatGunComponent.OverheatGunMechanicState — DECLARES_PROPERTY → OverheatGunComponent.OverheatGunMechanicState.isOverheated (Runtime property descriptor)
- OverheatGunComponent.OverheatGunMechanicState — DECLARES_PROPERTY → OverheatGunComponent.OverheatGunMechanicState.overheatState (Runtime property descriptor)
- OverheatGunComponent.OverheatGunMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState (Runtime class __bases__)
- OverheatGunComponent.ReprInjector — DECLARES_METHOD → OverheatGunComponent.ReprInjector.simple (Runtime class dictionary)
- OverheatGunComponent.ReprInjector — DECLARES_METHOD → OverheatGunComponent.ReprInjector.withParent (Runtime class dictionary)
- OverheatGunComponent.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_METHOD → OverheatGunComponent.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent — DECLARES_PROPERTY → OverheatGunComponent.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- OverheatGunComponent.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- OverheatGunComponent.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- OverheatGunComponent.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- OverheatGunComponent.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- OverheatGunComponent.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- OverheatGunComponent.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- OverheatGunComponent.VehicleMechanicKey — DECLARES_PROPERTY → OverheatGunComponent.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- OverheatGunComponent.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- OverheatGunComponent — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams (Instance found in module global namespace)
- OverheatGunComponent — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState (Instance found in module global namespace)
- OverheatGunComponent — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:10Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 75 relationships.
