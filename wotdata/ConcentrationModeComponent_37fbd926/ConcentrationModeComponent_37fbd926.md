# ConcentrationModeComponent runtime API

- Module: ConcentrationModeComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:47Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### ConcentrationModeComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "BigWorld", 
    "CONCENTRATION_MODE_STATE", 
    "ConcentrationModeComponent", 
    "ConcentrationModeState", 
    "IMechanicCommandsComponent", 
    "IMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "ReprInjector", 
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

### ConcentrationModeComponent.CONCENTRATION_MODE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ACTIVE", 
    "COOLDOWN", 
    "DEPLOYING", 
    "DISABLED", 
    "IDLE", 
    "READY", 
    "toString"
  ], 
  "bases": []
}

### ConcentrationModeComponent.CONCENTRATION_MODE_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.CONCENTRATION_MODE_STATE"
}

### ConcentrationModeComponent.ConcentrationModeComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "DEFAULT_MODE_STATE", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "commandsEvents", 
    "getMechanicState", 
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

### ConcentrationModeComponent.ConcentrationModeComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.ConcentrationModeComponent"
}

### ConcentrationModeComponent.ConcentrationModeComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.ConcentrationModeComponent"
}

### ConcentrationModeComponent.ConcentrationModeComponent.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ConcentrationModeComponent.ConcentrationModeComponent"
}

### ConcentrationModeComponent.ConcentrationModeComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.ConcentrationModeComponent"
}

### ConcentrationModeComponent.ConcentrationModeComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.ConcentrationModeComponent"
}

### ConcentrationModeComponent.ConcentrationModeComponent.set_status

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.ConcentrationModeComponent"
}

### ConcentrationModeComponent.ConcentrationModeComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ConcentrationModeComponent.ConcentrationModeComponent"
}

### ConcentrationModeComponent.ConcentrationModeComponent.tryActivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.ConcentrationModeComponent"
}

### ConcentrationModeComponent.ConcentrationModeComponent.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ConcentrationModeComponent.ConcentrationModeComponent"
}

### ConcentrationModeComponent.ConcentrationModeState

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
    "ConcentrationModeComponent.ConcentrationModeState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### ConcentrationModeComponent.ConcentrationModeState.fromComponentStatus

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.ConcentrationModeState"
}

### ConcentrationModeComponent.ConcentrationModeState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.ConcentrationModeState"
}

### ConcentrationModeComponent.ConcentrationModeState.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ConcentrationModeComponent.ConcentrationModeState"
}

### ConcentrationModeComponent.ConcentrationModeState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ConcentrationModeComponent.ConcentrationModeState"
}

### ConcentrationModeComponent.IMechanicCommandsComponent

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

### ConcentrationModeComponent.IMechanicCommandsComponent.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ConcentrationModeComponent.IMechanicCommandsComponent"
}

### ConcentrationModeComponent.IMechanicComponent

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

### ConcentrationModeComponent.IMechanicState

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

### ConcentrationModeComponent.IMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.IMechanicState"
}

### ConcentrationModeComponent.IMechanicStatesComponent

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

### ConcentrationModeComponent.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.IMechanicStatesComponent"
}

### ConcentrationModeComponent.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ConcentrationModeComponent.IMechanicStatesComponent"
}

### ConcentrationModeComponent.ReprInjector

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

### ConcentrationModeComponent.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.ReprInjector"
}

### ConcentrationModeComponent.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.ReprInjector"
}

### ConcentrationModeComponent.VehicleDynamicComponent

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

### ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

### ConcentrationModeComponent.VehicleMechanicCommand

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

### ConcentrationModeComponent.VehicleMechanicKey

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

### ConcentrationModeComponent.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ConcentrationModeComponent.VehicleMechanicKey"
}

### ConcentrationModeComponent.VehicleMechanicKeys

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

### ConcentrationModeComponent.createMechanicCommandsEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ConcentrationModeComponent.createMechanicPrefabSpawner

- Kind: function
- Signature: (vehicle, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ConcentrationModeComponent.createMechanicStatesEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ConcentrationModeComponent.namedtuple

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

- ConcentrationModeComponent.CONCENTRATION_MODE_STATE — DECLARES_METHOD → ConcentrationModeComponent.CONCENTRATION_MODE_STATE.toString (Runtime class dictionary)
- ConcentrationModeComponent.ConcentrationModeComponent — DECLARES_METHOD → ConcentrationModeComponent.ConcentrationModeComponent._onAppearanceReady (Runtime class dictionary)
- ConcentrationModeComponent.ConcentrationModeComponent — DECLARES_METHOD → ConcentrationModeComponent.ConcentrationModeComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- ConcentrationModeComponent.ConcentrationModeComponent — DECLARES_METHOD → ConcentrationModeComponent.ConcentrationModeComponent.getMechanicState (Runtime class dictionary)
- ConcentrationModeComponent.ConcentrationModeComponent — DECLARES_METHOD → ConcentrationModeComponent.ConcentrationModeComponent.onDestroy (Runtime class dictionary)
- ConcentrationModeComponent.ConcentrationModeComponent — DECLARES_METHOD → ConcentrationModeComponent.ConcentrationModeComponent.set_status (Runtime class dictionary)
- ConcentrationModeComponent.ConcentrationModeComponent — DECLARES_METHOD → ConcentrationModeComponent.ConcentrationModeComponent.tryActivate (Runtime class dictionary)
- ConcentrationModeComponent.ConcentrationModeComponent — DECLARES_PROPERTY → ConcentrationModeComponent.ConcentrationModeComponent.commandsEvents (Runtime property descriptor)
- ConcentrationModeComponent.ConcentrationModeComponent — DECLARES_PROPERTY → ConcentrationModeComponent.ConcentrationModeComponent.statesEvents (Runtime property descriptor)
- ConcentrationModeComponent.ConcentrationModeComponent — DECLARES_PROPERTY → ConcentrationModeComponent.ConcentrationModeComponent.vehicleMechanicKey (Runtime property descriptor)
- ConcentrationModeComponent.ConcentrationModeComponent — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- ConcentrationModeComponent.ConcentrationModeComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- ConcentrationModeComponent.ConcentrationModeComponent — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- ConcentrationModeComponent.ConcentrationModeComponent — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- ConcentrationModeComponent.ConcentrationModeState — DECLARES_METHOD → ConcentrationModeComponent.ConcentrationModeState.fromComponentStatus (Runtime class dictionary)
- ConcentrationModeComponent.ConcentrationModeState — DECLARES_METHOD → ConcentrationModeComponent.ConcentrationModeState.isTransition (Runtime class dictionary)
- ConcentrationModeComponent.ConcentrationModeState — DECLARES_PROPERTY → ConcentrationModeComponent.ConcentrationModeState.progress (Runtime property descriptor)
- ConcentrationModeComponent.ConcentrationModeState — DECLARES_PROPERTY → ConcentrationModeComponent.ConcentrationModeState.timeLeft (Runtime property descriptor)
- ConcentrationModeComponent.ConcentrationModeState — INHERITS → ConcentrationModeComponent.ConcentrationModeState (Runtime class __bases__)
- ConcentrationModeComponent.ConcentrationModeState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- ConcentrationModeComponent.IMechanicCommandsComponent — DECLARES_PROPERTY → ConcentrationModeComponent.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- ConcentrationModeComponent.IMechanicCommandsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- ConcentrationModeComponent.IMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- ConcentrationModeComponent.IMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- ConcentrationModeComponent.IMechanicStatesComponent — DECLARES_METHOD → ConcentrationModeComponent.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- ConcentrationModeComponent.IMechanicStatesComponent — DECLARES_PROPERTY → ConcentrationModeComponent.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- ConcentrationModeComponent.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- ConcentrationModeComponent.IMechanicState — DECLARES_METHOD → ConcentrationModeComponent.IMechanicState.isTransition (Runtime class dictionary)
- ConcentrationModeComponent.IMechanicState — INHERITS → __builtin__.object (Runtime class __bases__)
- ConcentrationModeComponent.ReprInjector — DECLARES_METHOD → ConcentrationModeComponent.ReprInjector.simple (Runtime class dictionary)
- ConcentrationModeComponent.ReprInjector — DECLARES_METHOD → ConcentrationModeComponent.ReprInjector.withParent (Runtime class dictionary)
- ConcentrationModeComponent.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_METHOD → ConcentrationModeComponent.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent — DECLARES_PROPERTY → ConcentrationModeComponent.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- ConcentrationModeComponent.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ConcentrationModeComponent.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- ConcentrationModeComponent.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- ConcentrationModeComponent.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- ConcentrationModeComponent.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- ConcentrationModeComponent.VehicleMechanicCommand — INHERITS → enum.Enum (Runtime class __bases__)
- ConcentrationModeComponent.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- ConcentrationModeComponent.VehicleMechanicKey — DECLARES_PROPERTY → ConcentrationModeComponent.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- ConcentrationModeComponent.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- ConcentrationModeComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- ConcentrationModeComponent — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:54Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 70 relationships.
