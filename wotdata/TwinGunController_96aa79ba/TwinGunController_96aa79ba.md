# TwinGunController runtime API

- Module: TwinGunController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:04Z
- Symbols: 80
- Resources: 0

## Runtime symbols

### TwinGunController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "AppearanceState", 
    "DUPLET_GUN_INDEXES_TUPLE", 
    "DefaultComponentAmmoState", 
    "IMechanicComponentLogic", 
    "ITwinShootGunComponent", 
    "ReprInjector", 
    "ShotParams", 
    "TwinGunAmmoState", 
    "TwinGunController", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createTwinShootingEvents", 
    "eventHandler", 
    "ifAppearanceReady", 
    "typing"
  ]
}

### TwinGunController.AppearanceState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ACTIVATED", 
    "COMPONENTS_CREATED", 
    "CONSTRUCTED", 
    "CREATED", 
    "DEACTIVATED", 
    "DESTROYED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### TwinGunController.DefaultComponentAmmoState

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

### TwinGunController.DefaultComponentAmmoState.canChangeVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.DefaultComponentAmmoState"
}

### TwinGunController.DefaultComponentAmmoState.canShootValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.DefaultComponentAmmoState"
}

### TwinGunController.DefaultComponentAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.DefaultComponentAmmoState"
}

### TwinGunController.DefaultComponentAmmoState.getShellReloadTimes

- Kind: method
- Signature: (self, currShell, shellChangeTime, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.DefaultComponentAmmoState"
}

### TwinGunController.DefaultComponentAmmoState.getShootPossibility

- Kind: method
- Signature: (self, currentShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.DefaultComponentAmmoState"
}

### TwinGunController.DefaultComponentAmmoState.getShotsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.DefaultComponentAmmoState"
}

### TwinGunController.DefaultComponentAmmoState.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.DefaultComponentAmmoState"
}

### TwinGunController.DefaultComponentAmmoState.isReloadingBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.DefaultComponentAmmoState"
}

### TwinGunController.IMechanicComponentLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "isValid", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### TwinGunController.IMechanicComponentLogic.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TwinGunController.IMechanicComponentLogic"
}

### TwinGunController.IMechanicComponentLogic.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TwinGunController.IMechanicComponentLogic"
}

### TwinGunController.ITwinShootGunComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getActiveGunIndexes", 
    "getAfterShotDelay", 
    "getNextGunIndexes", 
    "isDoubleBarrelMode"
  ], 
  "bases": [
    "vehicles.parts.guns.common.guns_interfaces.IGunComponent"
  ]
}

### TwinGunController.ITwinShootGunComponent.getActiveGunIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.ITwinShootGunComponent"
}

### TwinGunController.ITwinShootGunComponent.getAfterShotDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.ITwinShootGunComponent"
}

### TwinGunController.ITwinShootGunComponent.getNextGunIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.ITwinShootGunComponent"
}

### TwinGunController.ITwinShootGunComponent.isDoubleBarrelMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.ITwinShootGunComponent"
}

### TwinGunController.ReprInjector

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

### TwinGunController.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.ReprInjector"
}

### TwinGunController.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.ReprInjector"
}

### TwinGunController.ShotParams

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

### TwinGunController.TwinGunAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getShotsAmount"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

### TwinGunController.TwinGunAmmoState.getShotsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.TwinGunAmmoState"
}

### TwinGunController.TwinGunController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "APPEARANCE_READY_STATE", 
    "_TwinGunController__updateActiveGunIndexes", 
    "_TwinGunController__updateNextGunIndexes", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onAppearanceReset", 
    "_onComponentAppearanceUpdate", 
    "getActiveGunIndexes", 
    "getAfterShotDelay", 
    "getComponentParams", 
    "getNextGunIndexes", 
    "isDoubleBarrelMode", 
    "onCollectAmmoStates", 
    "onCollectShotParams", 
    "onDestroy", 
    "onDiscreteShot", 
    "onDoubleShot", 
    "set_activeGunIndexes", 
    "set_nextGunIndexes", 
    "shootingEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

### TwinGunController.TwinGunController._TwinGunController__updateActiveGunIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.TwinGunController"
}

### TwinGunController.TwinGunController._TwinGunController__updateNextGunIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.TwinGunController"
}

### TwinGunController.TwinGunController._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.TwinGunController"
}

### TwinGunController.TwinGunController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.TwinGunController"
}

### TwinGunController.TwinGunController._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.TwinGunController"
}

### TwinGunController.TwinGunController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.TwinGunController"
}

### TwinGunController.TwinGunController.getActiveGunIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.TwinGunController"
}

### TwinGunController.TwinGunController.getAfterShotDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.TwinGunController"
}

### TwinGunController.TwinGunController.getComponentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.TwinGunController"
}

### TwinGunController.TwinGunController.getNextGunIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.TwinGunController"
}

### TwinGunController.TwinGunController.isDoubleBarrelMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.TwinGunController"
}

### TwinGunController.TwinGunController.onCollectAmmoStates

- Kind: method
- Signature: (self, ammoStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.TwinGunController"
}

### TwinGunController.TwinGunController.onCollectShotParams

- Kind: method
- Signature: (self, shotParamsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.TwinGunController"
}

### TwinGunController.TwinGunController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.TwinGunController"
}

### TwinGunController.TwinGunController.onDiscreteShot

- Kind: method
- Signature: (self, gunIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.TwinGunController"
}

### TwinGunController.TwinGunController.onDoubleShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.TwinGunController"
}

### TwinGunController.TwinGunController.set_activeGunIndexes

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.TwinGunController"
}

### TwinGunController.TwinGunController.set_nextGunIndexes

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.TwinGunController"
}

### TwinGunController.TwinGunController.shootingEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TwinGunController.TwinGunController"
}

### TwinGunController.TwinGunController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TwinGunController.TwinGunController"
}

### TwinGunController.VehicleDynamicComponent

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

### TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleMechanicKey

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

### TwinGunController.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TwinGunController.VehicleMechanicKey"
}

### TwinGunController.VehicleMechanicKeys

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

### TwinGunController.createTwinShootingEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### TwinGunController.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### TwinGunController.ifAppearanceReady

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

- TwinGunController.AppearanceState — INHERITS → enum.IntEnum (Runtime class __bases__)
- TwinGunController.DefaultComponentAmmoState — DECLARES_METHOD → TwinGunController.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- TwinGunController.DefaultComponentAmmoState — DECLARES_METHOD → TwinGunController.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- TwinGunController.DefaultComponentAmmoState — DECLARES_METHOD → TwinGunController.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- TwinGunController.DefaultComponentAmmoState — DECLARES_METHOD → TwinGunController.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- TwinGunController.DefaultComponentAmmoState — DECLARES_METHOD → TwinGunController.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- TwinGunController.DefaultComponentAmmoState — DECLARES_METHOD → TwinGunController.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- TwinGunController.DefaultComponentAmmoState — DECLARES_METHOD → TwinGunController.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- TwinGunController.DefaultComponentAmmoState — DECLARES_METHOD → TwinGunController.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- TwinGunController.DefaultComponentAmmoState — INHERITS → gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- TwinGunController.IMechanicComponentLogic — DECLARES_PROPERTY → TwinGunController.IMechanicComponentLogic.isValid (Runtime property descriptor)
- TwinGunController.IMechanicComponentLogic — DECLARES_PROPERTY → TwinGunController.IMechanicComponentLogic.vehicleMechanicKey (Runtime property descriptor)
- TwinGunController.IMechanicComponentLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- TwinGunController.ITwinShootGunComponent — DECLARES_METHOD → TwinGunController.ITwinShootGunComponent.getActiveGunIndexes (Runtime class dictionary)
- TwinGunController.ITwinShootGunComponent — DECLARES_METHOD → TwinGunController.ITwinShootGunComponent.getAfterShotDelay (Runtime class dictionary)
- TwinGunController.ITwinShootGunComponent — DECLARES_METHOD → TwinGunController.ITwinShootGunComponent.getNextGunIndexes (Runtime class dictionary)
- TwinGunController.ITwinShootGunComponent — DECLARES_METHOD → TwinGunController.ITwinShootGunComponent.isDoubleBarrelMode (Runtime class dictionary)
- TwinGunController.ITwinShootGunComponent — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunComponent (Runtime class __bases__)
- TwinGunController.ReprInjector — DECLARES_METHOD → TwinGunController.ReprInjector.simple (Runtime class dictionary)
- TwinGunController.ReprInjector — DECLARES_METHOD → TwinGunController.ReprInjector.withParent (Runtime class dictionary)
- TwinGunController.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- TwinGunController.ShotParams — INHERITS → __builtin__.object (Runtime class __bases__)
- TwinGunController.TwinGunAmmoState — DECLARES_METHOD → TwinGunController.TwinGunAmmoState.getShotsAmount (Runtime class dictionary)
- TwinGunController.TwinGunAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- TwinGunController.TwinGunController — DECLARES_METHOD → TwinGunController.TwinGunController._TwinGunController__updateActiveGunIndexes (Runtime class dictionary)
- TwinGunController.TwinGunController — DECLARES_METHOD → TwinGunController.TwinGunController._TwinGunController__updateNextGunIndexes (Runtime class dictionary)
- TwinGunController.TwinGunController — DECLARES_METHOD → TwinGunController.TwinGunController._collectComponentParams (Runtime class dictionary)
- TwinGunController.TwinGunController — DECLARES_METHOD → TwinGunController.TwinGunController._onAppearanceReady (Runtime class dictionary)
- TwinGunController.TwinGunController — DECLARES_METHOD → TwinGunController.TwinGunController._onAppearanceReset (Runtime class dictionary)
- TwinGunController.TwinGunController — DECLARES_METHOD → TwinGunController.TwinGunController._onComponentAppearanceUpdate (Runtime class dictionary)
- TwinGunController.TwinGunController — DECLARES_METHOD → TwinGunController.TwinGunController.getActiveGunIndexes (Runtime class dictionary)
- TwinGunController.TwinGunController — DECLARES_METHOD → TwinGunController.TwinGunController.getAfterShotDelay (Runtime class dictionary)
- TwinGunController.TwinGunController — DECLARES_METHOD → TwinGunController.TwinGunController.getComponentParams (Runtime class dictionary)
- TwinGunController.TwinGunController — DECLARES_METHOD → TwinGunController.TwinGunController.getNextGunIndexes (Runtime class dictionary)
- TwinGunController.TwinGunController — DECLARES_METHOD → TwinGunController.TwinGunController.isDoubleBarrelMode (Runtime class dictionary)
- TwinGunController.TwinGunController — DECLARES_METHOD → TwinGunController.TwinGunController.onCollectAmmoStates (Runtime class dictionary)
- TwinGunController.TwinGunController — DECLARES_METHOD → TwinGunController.TwinGunController.onCollectShotParams (Runtime class dictionary)
- TwinGunController.TwinGunController — DECLARES_METHOD → TwinGunController.TwinGunController.onDestroy (Runtime class dictionary)
- TwinGunController.TwinGunController — DECLARES_METHOD → TwinGunController.TwinGunController.onDiscreteShot (Runtime class dictionary)
- TwinGunController.TwinGunController — DECLARES_METHOD → TwinGunController.TwinGunController.onDoubleShot (Runtime class dictionary)
- TwinGunController.TwinGunController — DECLARES_METHOD → TwinGunController.TwinGunController.set_activeGunIndexes (Runtime class dictionary)
- TwinGunController.TwinGunController — DECLARES_METHOD → TwinGunController.TwinGunController.set_nextGunIndexes (Runtime class dictionary)
- TwinGunController.TwinGunController — DECLARES_PROPERTY → TwinGunController.TwinGunController.shootingEvents (Runtime property descriptor)
- TwinGunController.TwinGunController — DECLARES_PROPERTY → TwinGunController.TwinGunController.vehicleMechanicKey (Runtime property descriptor)
- TwinGunController.TwinGunController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- TwinGunController.TwinGunController — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- TwinGunController.TwinGunController — INHERITS → vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent (Runtime class __bases__)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_METHOD → TwinGunController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent — DECLARES_PROPERTY → TwinGunController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- TwinGunController.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- TwinGunController.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- TwinGunController.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- TwinGunController.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- TwinGunController.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- TwinGunController.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- TwinGunController.VehicleMechanicKey — DECLARES_PROPERTY → TwinGunController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- TwinGunController.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- TwinGunController — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:04Z | runtime_introspection | Read-only REPL inventory: 80 symbols and 83 relationships.
