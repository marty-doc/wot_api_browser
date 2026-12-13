# ExtraShotClipComponent runtime API

- Module: ExtraShotClipComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:28Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### ExtraShotClipComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AmmoShootPossibility", 
    "DefaultComponentAmmoState", 
    "ExtraShotAmmoState", 
    "ExtraShotClipComponent", 
    "ExtraShotClipStates", 
    "IGunMechanicComponent", 
    "ReprInjector", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "eventHandler"
  ]
}

### ExtraShotClipComponent.AmmoShootPossibility

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ALLOWED", 
    "DENIED", 
    "NOT_DEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### ExtraShotClipComponent.DefaultComponentAmmoState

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

### ExtraShotClipComponent.DefaultComponentAmmoState.canChangeVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.DefaultComponentAmmoState"
}

### ExtraShotClipComponent.DefaultComponentAmmoState.canShootValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.DefaultComponentAmmoState"
}

### ExtraShotClipComponent.DefaultComponentAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.DefaultComponentAmmoState"
}

### ExtraShotClipComponent.DefaultComponentAmmoState.getShellReloadTimes

- Kind: method
- Signature: (self, currShell, shellChangeTime, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.DefaultComponentAmmoState"
}

### ExtraShotClipComponent.DefaultComponentAmmoState.getShootPossibility

- Kind: method
- Signature: (self, currentShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.DefaultComponentAmmoState"
}

### ExtraShotClipComponent.DefaultComponentAmmoState.getShotsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.DefaultComponentAmmoState"
}

### ExtraShotClipComponent.DefaultComponentAmmoState.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.DefaultComponentAmmoState"
}

### ExtraShotClipComponent.DefaultComponentAmmoState.isReloadingBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.DefaultComponentAmmoState"
}

### ExtraShotClipComponent.ExtraShotAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "extraReloadState", 
    "getShootPossibility", 
    "isReloadAfterShot"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

### ExtraShotClipComponent.ExtraShotAmmoState.extraReloadState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtraShotClipComponent.ExtraShotAmmoState"
}

### ExtraShotClipComponent.ExtraShotAmmoState.getShootPossibility

- Kind: method
- Signature: (self, currentShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.ExtraShotAmmoState"
}

### ExtraShotClipComponent.ExtraShotAmmoState.isReloadAfterShot

- Kind: method
- Signature: (self, timeLeft, baseTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.ExtraShotAmmoState"
}

### ExtraShotClipComponent.ExtraShotClipComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "onCollectAmmoStates", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent"
  ]
}

### ExtraShotClipComponent.ExtraShotClipComponent.onCollectAmmoStates

- Kind: method
- Signature: (self, ammoStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.ExtraShotClipComponent"
}

### ExtraShotClipComponent.ExtraShotClipComponent.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtraShotClipComponent.ExtraShotClipComponent"
}

### ExtraShotClipComponent.ExtraShotClipStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EXTRA_FULL_RELOAD", 
    "FULL_RELOAD_WITH_EXTRA_TIME", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ExtraShotClipComponent.IGunMechanicComponent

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

### ExtraShotClipComponent.ReprInjector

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

### ExtraShotClipComponent.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.ReprInjector"
}

### ExtraShotClipComponent.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.ReprInjector"
}

### ExtraShotClipComponent.VehicleDynamicComponent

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

### ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

### ExtraShotClipComponent.VehicleMechanicKey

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

### ExtraShotClipComponent.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtraShotClipComponent.VehicleMechanicKey"
}

### ExtraShotClipComponent.VehicleMechanicKeys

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

### ExtraShotClipComponent.eventHandler

- Kind: function
- Signature: (func)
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

- ExtraShotClipComponent.AmmoShootPossibility — INHERITS → enum.IntEnum (Runtime class __bases__)
- ExtraShotClipComponent.DefaultComponentAmmoState — DECLARES_METHOD → ExtraShotClipComponent.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- ExtraShotClipComponent.DefaultComponentAmmoState — DECLARES_METHOD → ExtraShotClipComponent.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- ExtraShotClipComponent.DefaultComponentAmmoState — DECLARES_METHOD → ExtraShotClipComponent.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- ExtraShotClipComponent.DefaultComponentAmmoState — DECLARES_METHOD → ExtraShotClipComponent.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- ExtraShotClipComponent.DefaultComponentAmmoState — DECLARES_METHOD → ExtraShotClipComponent.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- ExtraShotClipComponent.DefaultComponentAmmoState — DECLARES_METHOD → ExtraShotClipComponent.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- ExtraShotClipComponent.DefaultComponentAmmoState — DECLARES_METHOD → ExtraShotClipComponent.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- ExtraShotClipComponent.DefaultComponentAmmoState — DECLARES_METHOD → ExtraShotClipComponent.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- ExtraShotClipComponent.DefaultComponentAmmoState — INHERITS → gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- ExtraShotClipComponent.ExtraShotAmmoState — DECLARES_METHOD → ExtraShotClipComponent.ExtraShotAmmoState.getShootPossibility (Runtime class dictionary)
- ExtraShotClipComponent.ExtraShotAmmoState — DECLARES_METHOD → ExtraShotClipComponent.ExtraShotAmmoState.isReloadAfterShot (Runtime class dictionary)
- ExtraShotClipComponent.ExtraShotAmmoState — DECLARES_PROPERTY → ExtraShotClipComponent.ExtraShotAmmoState.extraReloadState (Runtime property descriptor)
- ExtraShotClipComponent.ExtraShotAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- ExtraShotClipComponent.ExtraShotClipComponent — DECLARES_METHOD → ExtraShotClipComponent.ExtraShotClipComponent.onCollectAmmoStates (Runtime class dictionary)
- ExtraShotClipComponent.ExtraShotClipComponent — DECLARES_PROPERTY → ExtraShotClipComponent.ExtraShotClipComponent.vehicleMechanicKey (Runtime property descriptor)
- ExtraShotClipComponent.ExtraShotClipComponent — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- ExtraShotClipComponent.ExtraShotClipComponent — INHERITS → vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent (Runtime class __bases__)
- ExtraShotClipComponent.ExtraShotClipStates — INHERITS → __builtin__.object (Runtime class __bases__)
- ExtraShotClipComponent.IGunMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- ExtraShotClipComponent.IGunMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- ExtraShotClipComponent.ReprInjector — DECLARES_METHOD → ExtraShotClipComponent.ReprInjector.simple (Runtime class dictionary)
- ExtraShotClipComponent.ReprInjector — DECLARES_METHOD → ExtraShotClipComponent.ReprInjector.withParent (Runtime class dictionary)
- ExtraShotClipComponent.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_METHOD → ExtraShotClipComponent.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent — DECLARES_PROPERTY → ExtraShotClipComponent.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- ExtraShotClipComponent.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ExtraShotClipComponent.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- ExtraShotClipComponent.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- ExtraShotClipComponent.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- ExtraShotClipComponent.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- ExtraShotClipComponent.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- ExtraShotClipComponent.VehicleMechanicKey — DECLARES_PROPERTY → ExtraShotClipComponent.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- ExtraShotClipComponent.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:28Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 59 relationships.
