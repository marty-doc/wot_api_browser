# ShellCalibrationController runtime API

- Module: ShellCalibrationController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:56Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### ShellCalibrationController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "IGunMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "IMechanicStatesEvents", 
    "ReprInjector", 
    "SHELL_CALIBRATION_STATE", 
    "ShellCalibrationAmmoState", 
    "ShellCalibrationController", 
    "ShellCalibrationModeState", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "eventHandler", 
    "getVehicleDescrMechanicParams", 
    "namedtuple"
  ]
}

### ShellCalibrationController.IGunMechanicComponent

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

### ShellCalibrationController.IMechanicState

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

### ShellCalibrationController.IMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.IMechanicState"
}

### ShellCalibrationController.IMechanicStatesComponent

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

### ShellCalibrationController.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.IMechanicStatesComponent"
}

### ShellCalibrationController.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellCalibrationController.IMechanicStatesComponent"
}

### ShellCalibrationController.IMechanicStatesEvents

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

### ShellCalibrationController.ReprInjector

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

### ShellCalibrationController.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.ReprInjector"
}

### ShellCalibrationController.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.ReprInjector"
}

### ShellCalibrationController.SHELL_CALIBRATION_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "INACTIVE", 
    "NON_PENETRATION_BONUS", 
    "PENETRATION_BONUS", 
    "READY", 
    "WAITING_RESULT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### ShellCalibrationController.ShellCalibrationAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getAmmoMode"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

### ShellCalibrationController.ShellCalibrationAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.ShellCalibrationAmmoState"
}

### ShellCalibrationController.ShellCalibrationController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "getMechanicState", 
    "onCollectAmmoStates", 
    "onDestroy", 
    "set_status", 
    "statesEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### ShellCalibrationController.ShellCalibrationController._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.ShellCalibrationController"
}

### ShellCalibrationController.ShellCalibrationController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.ShellCalibrationController"
}

### ShellCalibrationController.ShellCalibrationController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.ShellCalibrationController"
}

### ShellCalibrationController.ShellCalibrationController._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.ShellCalibrationController"
}

### ShellCalibrationController.ShellCalibrationController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.ShellCalibrationController"
}

### ShellCalibrationController.ShellCalibrationController.onCollectAmmoStates

- Kind: method
- Signature: (self, ammoStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.ShellCalibrationController"
}

### ShellCalibrationController.ShellCalibrationController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.ShellCalibrationController"
}

### ShellCalibrationController.ShellCalibrationController.set_status

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.ShellCalibrationController"
}

### ShellCalibrationController.ShellCalibrationController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellCalibrationController.ShellCalibrationController"
}

### ShellCalibrationController.ShellCalibrationController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellCalibrationController.ShellCalibrationController"
}

### ShellCalibrationController.ShellCalibrationModeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "isNonPenBonusActive", 
    "isPenBonusActive", 
    "isTransition", 
    "isWaitingResult"
  ], 
  "bases": [
    "ShellCalibrationController.ShellCalibrationModeState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### ShellCalibrationController.ShellCalibrationModeState.isNonPenBonusActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellCalibrationController.ShellCalibrationModeState"
}

### ShellCalibrationController.ShellCalibrationModeState.isPenBonusActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellCalibrationController.ShellCalibrationModeState"
}

### ShellCalibrationController.ShellCalibrationModeState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.ShellCalibrationModeState"
}

### ShellCalibrationController.ShellCalibrationModeState.isWaitingResult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellCalibrationController.ShellCalibrationModeState"
}

### ShellCalibrationController.VehicleDynamicComponent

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

### ShellCalibrationController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellCalibrationController.VehicleDynamicComponent"
}

### ShellCalibrationController.VehicleMechanicKey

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

### ShellCalibrationController.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellCalibrationController.VehicleMechanicKey"
}

### ShellCalibrationController.VehicleMechanicKeys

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

### ShellCalibrationController.createMechanicPrefabSpawner

- Kind: function
- Signature: (vehicle, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ShellCalibrationController.createMechanicStatesEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ShellCalibrationController.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ShellCalibrationController.getVehicleDescrMechanicParams

- Kind: function
- Signature: (vehicleDescriptor, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ShellCalibrationController.namedtuple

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

- ShellCalibrationController.IGunMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- ShellCalibrationController.IGunMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- ShellCalibrationController.IMechanicStatesComponent — DECLARES_METHOD → ShellCalibrationController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- ShellCalibrationController.IMechanicStatesComponent — DECLARES_PROPERTY → ShellCalibrationController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- ShellCalibrationController.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- ShellCalibrationController.IMechanicStatesEvents — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- ShellCalibrationController.IMechanicStatesEvents — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic (Runtime class __bases__)
- ShellCalibrationController.IMechanicState — DECLARES_METHOD → ShellCalibrationController.IMechanicState.isTransition (Runtime class dictionary)
- ShellCalibrationController.IMechanicState — INHERITS → __builtin__.object (Runtime class __bases__)
- ShellCalibrationController.ReprInjector — DECLARES_METHOD → ShellCalibrationController.ReprInjector.simple (Runtime class dictionary)
- ShellCalibrationController.ReprInjector — DECLARES_METHOD → ShellCalibrationController.ReprInjector.withParent (Runtime class dictionary)
- ShellCalibrationController.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- ShellCalibrationController.SHELL_CALIBRATION_STATE — INHERITS → enum.IntEnum (Runtime class __bases__)
- ShellCalibrationController.ShellCalibrationAmmoState — DECLARES_METHOD → ShellCalibrationController.ShellCalibrationAmmoState.getAmmoMode (Runtime class dictionary)
- ShellCalibrationController.ShellCalibrationAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- ShellCalibrationController.ShellCalibrationController — DECLARES_METHOD → ShellCalibrationController.ShellCalibrationController._collectComponentParams (Runtime class dictionary)
- ShellCalibrationController.ShellCalibrationController — DECLARES_METHOD → ShellCalibrationController.ShellCalibrationController._onAppearanceReady (Runtime class dictionary)
- ShellCalibrationController.ShellCalibrationController — DECLARES_METHOD → ShellCalibrationController.ShellCalibrationController._onComponentAppearanceUpdate (Runtime class dictionary)
- ShellCalibrationController.ShellCalibrationController — DECLARES_METHOD → ShellCalibrationController.ShellCalibrationController._onComponentAvatarUpdate (Runtime class dictionary)
- ShellCalibrationController.ShellCalibrationController — DECLARES_METHOD → ShellCalibrationController.ShellCalibrationController.getMechanicState (Runtime class dictionary)
- ShellCalibrationController.ShellCalibrationController — DECLARES_METHOD → ShellCalibrationController.ShellCalibrationController.onCollectAmmoStates (Runtime class dictionary)
- ShellCalibrationController.ShellCalibrationController — DECLARES_METHOD → ShellCalibrationController.ShellCalibrationController.onDestroy (Runtime class dictionary)
- ShellCalibrationController.ShellCalibrationController — DECLARES_METHOD → ShellCalibrationController.ShellCalibrationController.set_status (Runtime class dictionary)
- ShellCalibrationController.ShellCalibrationController — DECLARES_PROPERTY → ShellCalibrationController.ShellCalibrationController.statesEvents (Runtime property descriptor)
- ShellCalibrationController.ShellCalibrationController — DECLARES_PROPERTY → ShellCalibrationController.ShellCalibrationController.vehicleMechanicKey (Runtime property descriptor)
- ShellCalibrationController.ShellCalibrationController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- ShellCalibrationController.ShellCalibrationController — INHERITS → vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent (Runtime class __bases__)
- ShellCalibrationController.ShellCalibrationController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- ShellCalibrationController.ShellCalibrationModeState — DECLARES_METHOD → ShellCalibrationController.ShellCalibrationModeState.isTransition (Runtime class dictionary)
- ShellCalibrationController.ShellCalibrationModeState — DECLARES_PROPERTY → ShellCalibrationController.ShellCalibrationModeState.isNonPenBonusActive (Runtime property descriptor)
- ShellCalibrationController.ShellCalibrationModeState — DECLARES_PROPERTY → ShellCalibrationController.ShellCalibrationModeState.isPenBonusActive (Runtime property descriptor)
- ShellCalibrationController.ShellCalibrationModeState — DECLARES_PROPERTY → ShellCalibrationController.ShellCalibrationModeState.isWaitingResult (Runtime property descriptor)
- ShellCalibrationController.ShellCalibrationModeState — INHERITS → ShellCalibrationController.ShellCalibrationModeState (Runtime class __bases__)
- ShellCalibrationController.ShellCalibrationModeState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_METHOD → ShellCalibrationController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- ShellCalibrationController.VehicleDynamicComponent — DECLARES_PROPERTY → ShellCalibrationController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- ShellCalibrationController.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ShellCalibrationController.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- ShellCalibrationController.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- ShellCalibrationController.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- ShellCalibrationController.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- ShellCalibrationController.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- ShellCalibrationController.VehicleMechanicKey — DECLARES_PROPERTY → ShellCalibrationController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- ShellCalibrationController.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:56Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 69 relationships.
