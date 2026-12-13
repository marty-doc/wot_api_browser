# SupportWeaponComponent runtime API

- Module: SupportWeaponComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:50Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### SupportWeaponComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BigWorld", 
    "IMechanicCommandsComponent", 
    "IMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "ReprInjector", 
    "SECONDARY_GUN_STATE", 
    "SupportWeaponComponent", 
    "SupportWeaponState", 
    "UNKNOWN_GUN_INSTALLATION_INDEX", 
    "VehicleDynamicComponent", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createMechanicCommandsEvents", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "division", 
    "namedtuple", 
    "typing"
  ]
}

### SupportWeaponComponent.IMechanicCommandsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "commandsEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SupportWeaponComponent.IMechanicCommandsComponent.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SupportWeaponComponent.IMechanicCommandsComponent"
}

### SupportWeaponComponent.IMechanicComponent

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

### SupportWeaponComponent.IMechanicState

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

### SupportWeaponComponent.IMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.IMechanicState"
}

### SupportWeaponComponent.IMechanicStatesComponent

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

### SupportWeaponComponent.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.IMechanicStatesComponent"
}

### SupportWeaponComponent.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SupportWeaponComponent.IMechanicStatesComponent"
}

### SupportWeaponComponent.ReprInjector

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

### SupportWeaponComponent.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.ReprInjector"
}

### SupportWeaponComponent.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.ReprInjector"
}

### SupportWeaponComponent.SECONDARY_GUN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "COOLDOWN", 
    "DISABLED", 
    "IDLE", 
    "READY", 
    "toString"
  ], 
  "bases": []
}

### SupportWeaponComponent.SECONDARY_GUN_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.SECONDARY_GUN_STATE"
}

### SupportWeaponComponent.SupportWeaponComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "DEFAULT_WEAPON_STATE", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "commandsEvents", 
    "getMechanicState", 
    "getSupportInstallationIndex", 
    "onDestroy", 
    "set_status", 
    "statesEvents", 
    "tryActivate", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### SupportWeaponComponent.SupportWeaponComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.SupportWeaponComponent"
}

### SupportWeaponComponent.SupportWeaponComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.SupportWeaponComponent"
}

### SupportWeaponComponent.SupportWeaponComponent.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SupportWeaponComponent.SupportWeaponComponent"
}

### SupportWeaponComponent.SupportWeaponComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.SupportWeaponComponent"
}

### SupportWeaponComponent.SupportWeaponComponent.getSupportInstallationIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.SupportWeaponComponent"
}

### SupportWeaponComponent.SupportWeaponComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.SupportWeaponComponent"
}

### SupportWeaponComponent.SupportWeaponComponent.set_status

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.SupportWeaponComponent"
}

### SupportWeaponComponent.SupportWeaponComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SupportWeaponComponent.SupportWeaponComponent"
}

### SupportWeaponComponent.SupportWeaponComponent.tryActivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.SupportWeaponComponent"
}

### SupportWeaponComponent.SupportWeaponComponent.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SupportWeaponComponent.SupportWeaponComponent"
}

### SupportWeaponComponent.SupportWeaponState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "fromComponentStatus", 
    "isTransition", 
    "progress", 
    "timeLeft"
  ], 
  "bases": [
    "SupportWeaponComponent.SupportWeaponState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### SupportWeaponComponent.SupportWeaponState.fromComponentStatus

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.SupportWeaponState"
}

### SupportWeaponComponent.SupportWeaponState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.SupportWeaponState"
}

### SupportWeaponComponent.SupportWeaponState.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SupportWeaponComponent.SupportWeaponState"
}

### SupportWeaponComponent.SupportWeaponState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SupportWeaponComponent.SupportWeaponState"
}

### SupportWeaponComponent.UNKNOWN_GUN_INSTALLATION_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### SupportWeaponComponent.VehicleDynamicComponent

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

### SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

### SupportWeaponComponent.VehicleMechanicCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ACTIVATE", 
    "ALTERNATIVE_ACTIVATE", 
    "CANCELLED", 
    "DEACTIVATE", 
    "MANUAL_RELOAD", 
    "PREPARING", 
    "SWITCH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### SupportWeaponComponent.VehicleMechanicKey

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

### SupportWeaponComponent.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SupportWeaponComponent.VehicleMechanicKey"
}

### SupportWeaponComponent.VehicleMechanicKeys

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

### SupportWeaponComponent.createMechanicCommandsEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### SupportWeaponComponent.createMechanicPrefabSpawner

- Kind: function
- Signature: (vehicle, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### SupportWeaponComponent.createMechanicStatesEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### SupportWeaponComponent.namedtuple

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

- SupportWeaponComponent.IMechanicCommandsComponent — DECLARES_PROPERTY → SupportWeaponComponent.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- SupportWeaponComponent.IMechanicCommandsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- SupportWeaponComponent.IMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- SupportWeaponComponent.IMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- SupportWeaponComponent.IMechanicStatesComponent — DECLARES_METHOD → SupportWeaponComponent.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- SupportWeaponComponent.IMechanicStatesComponent — DECLARES_PROPERTY → SupportWeaponComponent.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- SupportWeaponComponent.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- SupportWeaponComponent.IMechanicState — DECLARES_METHOD → SupportWeaponComponent.IMechanicState.isTransition (Runtime class dictionary)
- SupportWeaponComponent.IMechanicState — INHERITS → __builtin__.object (Runtime class __bases__)
- SupportWeaponComponent.ReprInjector — DECLARES_METHOD → SupportWeaponComponent.ReprInjector.simple (Runtime class dictionary)
- SupportWeaponComponent.ReprInjector — DECLARES_METHOD → SupportWeaponComponent.ReprInjector.withParent (Runtime class dictionary)
- SupportWeaponComponent.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- SupportWeaponComponent.SECONDARY_GUN_STATE — DECLARES_METHOD → SupportWeaponComponent.SECONDARY_GUN_STATE.toString (Runtime class dictionary)
- SupportWeaponComponent.SupportWeaponComponent — DECLARES_METHOD → SupportWeaponComponent.SupportWeaponComponent._onAppearanceReady (Runtime class dictionary)
- SupportWeaponComponent.SupportWeaponComponent — DECLARES_METHOD → SupportWeaponComponent.SupportWeaponComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- SupportWeaponComponent.SupportWeaponComponent — DECLARES_METHOD → SupportWeaponComponent.SupportWeaponComponent.getMechanicState (Runtime class dictionary)
- SupportWeaponComponent.SupportWeaponComponent — DECLARES_METHOD → SupportWeaponComponent.SupportWeaponComponent.getSupportInstallationIndex (Runtime class dictionary)
- SupportWeaponComponent.SupportWeaponComponent — DECLARES_METHOD → SupportWeaponComponent.SupportWeaponComponent.onDestroy (Runtime class dictionary)
- SupportWeaponComponent.SupportWeaponComponent — DECLARES_METHOD → SupportWeaponComponent.SupportWeaponComponent.set_status (Runtime class dictionary)
- SupportWeaponComponent.SupportWeaponComponent — DECLARES_METHOD → SupportWeaponComponent.SupportWeaponComponent.tryActivate (Runtime class dictionary)
- SupportWeaponComponent.SupportWeaponComponent — DECLARES_PROPERTY → SupportWeaponComponent.SupportWeaponComponent.commandsEvents (Runtime property descriptor)
- SupportWeaponComponent.SupportWeaponComponent — DECLARES_PROPERTY → SupportWeaponComponent.SupportWeaponComponent.statesEvents (Runtime property descriptor)
- SupportWeaponComponent.SupportWeaponComponent — DECLARES_PROPERTY → SupportWeaponComponent.SupportWeaponComponent.vehicleMechanicKey (Runtime property descriptor)
- SupportWeaponComponent.SupportWeaponComponent — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- SupportWeaponComponent.SupportWeaponComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- SupportWeaponComponent.SupportWeaponComponent — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- SupportWeaponComponent.SupportWeaponComponent — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- SupportWeaponComponent.SupportWeaponState — DECLARES_METHOD → SupportWeaponComponent.SupportWeaponState.fromComponentStatus (Runtime class dictionary)
- SupportWeaponComponent.SupportWeaponState — DECLARES_METHOD → SupportWeaponComponent.SupportWeaponState.isTransition (Runtime class dictionary)
- SupportWeaponComponent.SupportWeaponState — DECLARES_PROPERTY → SupportWeaponComponent.SupportWeaponState.progress (Runtime property descriptor)
- SupportWeaponComponent.SupportWeaponState — DECLARES_PROPERTY → SupportWeaponComponent.SupportWeaponState.timeLeft (Runtime property descriptor)
- SupportWeaponComponent.SupportWeaponState — INHERITS → SupportWeaponComponent.SupportWeaponState (Runtime class __bases__)
- SupportWeaponComponent.SupportWeaponState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_METHOD → SupportWeaponComponent.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent — DECLARES_PROPERTY → SupportWeaponComponent.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- SupportWeaponComponent.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SupportWeaponComponent.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- SupportWeaponComponent.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- SupportWeaponComponent.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- SupportWeaponComponent.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- SupportWeaponComponent.VehicleMechanicCommand — INHERITS → enum.Enum (Runtime class __bases__)
- SupportWeaponComponent.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- SupportWeaponComponent.VehicleMechanicKey — DECLARES_PROPERTY → SupportWeaponComponent.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- SupportWeaponComponent.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- SupportWeaponComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- SupportWeaponComponent — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:50Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 71 relationships.
