# AutoreloaderSurgeController runtime API

- Module: AutoreloaderSurgeController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:32Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### AutoreloaderSurgeController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "AUTORELOADER_SURGE_RESTRICTION", 
    "AUTORELOADER_SURGE_STATE", 
    "AutoreloaderSurgeController", 
    "AutoreloaderSurgeState", 
    "BigWorld", 
    "IMechanicCommandsComponent", 
    "IMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "ReprInjector", 
    "VehicleDynamicComponent", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "_LOG_AUTORELOADER_SURGE_DEBUG", 
    "_logger", 
    "absolute_import", 
    "clamp01", 
    "createMechanicCommandsEvents", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "division", 
    "getVehicleDescrMechanicParams", 
    "logging", 
    "typing"
  ]
}

### AutoreloaderSurgeController.AUTORELOADER_SURGE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ALREADY_ACTIVE", 
    "CLIP_FULL", 
    "NO_AMMO", 
    "NO_CHARGES", 
    "NO_RESTRICTION", 
    "SHORT_RELOAD_TIME", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getTopPriorityRestriction"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### AutoreloaderSurgeController.AUTORELOADER_SURGE_RESTRICTION.getTopPriorityRestriction

- Kind: method
- Signature: (cls, restrictions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.AUTORELOADER_SURGE_RESTRICTION"
}

### AutoreloaderSurgeController.AUTORELOADER_SURGE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "CHARGING", 
    "IN_USE", 
    "MAX_CHARGES", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### AutoreloaderSurgeController.AutoreloaderSurgeController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_AutoreloaderSurgeController__updateMechanicState", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "commandsEvents", 
    "getComponentParams", 
    "getMechanicState", 
    "onDestroy", 
    "set_abilityState", 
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

### AutoreloaderSurgeController.AutoreloaderSurgeController._AutoreloaderSurgeController__updateMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

### AutoreloaderSurgeController.AutoreloaderSurgeController._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

### AutoreloaderSurgeController.AutoreloaderSurgeController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

### AutoreloaderSurgeController.AutoreloaderSurgeController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

### AutoreloaderSurgeController.AutoreloaderSurgeController.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

### AutoreloaderSurgeController.AutoreloaderSurgeController.getComponentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

### AutoreloaderSurgeController.AutoreloaderSurgeController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

### AutoreloaderSurgeController.AutoreloaderSurgeController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

### AutoreloaderSurgeController.AutoreloaderSurgeController.set_abilityState

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

### AutoreloaderSurgeController.AutoreloaderSurgeController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

### AutoreloaderSurgeController.AutoreloaderSurgeController.tryActivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

### AutoreloaderSurgeController.AutoreloaderSurgeController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

### AutoreloaderSurgeController.AutoreloaderSurgeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "chargeTime", 
    "fromComponentStatus", 
    "isTransition", 
    "progress"
  ], 
  "bases": [
    "AutoreloaderSurgeController.AutoreloaderSurgeState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### AutoreloaderSurgeController.AutoreloaderSurgeState.chargeTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeState"
}

### AutoreloaderSurgeController.AutoreloaderSurgeState.fromComponentStatus

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeState"
}

### AutoreloaderSurgeController.AutoreloaderSurgeState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeState"
}

### AutoreloaderSurgeController.AutoreloaderSurgeState.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeState"
}

### AutoreloaderSurgeController.IMechanicCommandsComponent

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

### AutoreloaderSurgeController.IMechanicCommandsComponent.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoreloaderSurgeController.IMechanicCommandsComponent"
}

### AutoreloaderSurgeController.IMechanicComponent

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

### AutoreloaderSurgeController.IMechanicState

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

### AutoreloaderSurgeController.IMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.IMechanicState"
}

### AutoreloaderSurgeController.IMechanicStatesComponent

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

### AutoreloaderSurgeController.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.IMechanicStatesComponent"
}

### AutoreloaderSurgeController.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoreloaderSurgeController.IMechanicStatesComponent"
}

### AutoreloaderSurgeController.ReprInjector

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

### AutoreloaderSurgeController.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.ReprInjector"
}

### AutoreloaderSurgeController.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.ReprInjector"
}

### AutoreloaderSurgeController.VehicleDynamicComponent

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

### AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleMechanicCommand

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

### AutoreloaderSurgeController.VehicleMechanicKey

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

### AutoreloaderSurgeController.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoreloaderSurgeController.VehicleMechanicKey"
}

### AutoreloaderSurgeController.VehicleMechanicKeys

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

### AutoreloaderSurgeController._LOG_AUTORELOADER_SURGE_DEBUG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### AutoreloaderSurgeController._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### AutoreloaderSurgeController.clamp01

- Kind: function
- Signature: (val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AutoreloaderSurgeController.createMechanicCommandsEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AutoreloaderSurgeController.createMechanicPrefabSpawner

- Kind: function
- Signature: (vehicle, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AutoreloaderSurgeController.createMechanicStatesEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AutoreloaderSurgeController.getVehicleDescrMechanicParams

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

- AutoreloaderSurgeController.AUTORELOADER_SURGE_RESTRICTION — DECLARES_METHOD → AutoreloaderSurgeController.AUTORELOADER_SURGE_RESTRICTION.getTopPriorityRestriction (Runtime class dictionary)
- AutoreloaderSurgeController.AUTORELOADER_SURGE_RESTRICTION — INHERITS → enum.IntEnum (Runtime class __bases__)
- AutoreloaderSurgeController.AUTORELOADER_SURGE_STATE — INHERITS → enum.IntEnum (Runtime class __bases__)
- AutoreloaderSurgeController.AutoreloaderSurgeController — DECLARES_METHOD → AutoreloaderSurgeController.AutoreloaderSurgeController._AutoreloaderSurgeController__updateMechanicState (Runtime class dictionary)
- AutoreloaderSurgeController.AutoreloaderSurgeController — DECLARES_METHOD → AutoreloaderSurgeController.AutoreloaderSurgeController._collectComponentParams (Runtime class dictionary)
- AutoreloaderSurgeController.AutoreloaderSurgeController — DECLARES_METHOD → AutoreloaderSurgeController.AutoreloaderSurgeController._onAppearanceReady (Runtime class dictionary)
- AutoreloaderSurgeController.AutoreloaderSurgeController — DECLARES_METHOD → AutoreloaderSurgeController.AutoreloaderSurgeController._onComponentAppearanceUpdate (Runtime class dictionary)
- AutoreloaderSurgeController.AutoreloaderSurgeController — DECLARES_METHOD → AutoreloaderSurgeController.AutoreloaderSurgeController.getComponentParams (Runtime class dictionary)
- AutoreloaderSurgeController.AutoreloaderSurgeController — DECLARES_METHOD → AutoreloaderSurgeController.AutoreloaderSurgeController.getMechanicState (Runtime class dictionary)
- AutoreloaderSurgeController.AutoreloaderSurgeController — DECLARES_METHOD → AutoreloaderSurgeController.AutoreloaderSurgeController.onDestroy (Runtime class dictionary)
- AutoreloaderSurgeController.AutoreloaderSurgeController — DECLARES_METHOD → AutoreloaderSurgeController.AutoreloaderSurgeController.set_abilityState (Runtime class dictionary)
- AutoreloaderSurgeController.AutoreloaderSurgeController — DECLARES_METHOD → AutoreloaderSurgeController.AutoreloaderSurgeController.tryActivate (Runtime class dictionary)
- AutoreloaderSurgeController.AutoreloaderSurgeController — DECLARES_PROPERTY → AutoreloaderSurgeController.AutoreloaderSurgeController.commandsEvents (Runtime property descriptor)
- AutoreloaderSurgeController.AutoreloaderSurgeController — DECLARES_PROPERTY → AutoreloaderSurgeController.AutoreloaderSurgeController.statesEvents (Runtime property descriptor)
- AutoreloaderSurgeController.AutoreloaderSurgeController — DECLARES_PROPERTY → AutoreloaderSurgeController.AutoreloaderSurgeController.vehicleMechanicKey (Runtime property descriptor)
- AutoreloaderSurgeController.AutoreloaderSurgeController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- AutoreloaderSurgeController.AutoreloaderSurgeController — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- AutoreloaderSurgeController.AutoreloaderSurgeController — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- AutoreloaderSurgeController.AutoreloaderSurgeController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- AutoreloaderSurgeController.AutoreloaderSurgeState — DECLARES_METHOD → AutoreloaderSurgeController.AutoreloaderSurgeState.fromComponentStatus (Runtime class dictionary)
- AutoreloaderSurgeController.AutoreloaderSurgeState — DECLARES_METHOD → AutoreloaderSurgeController.AutoreloaderSurgeState.isTransition (Runtime class dictionary)
- AutoreloaderSurgeController.AutoreloaderSurgeState — DECLARES_PROPERTY → AutoreloaderSurgeController.AutoreloaderSurgeState.chargeTime (Runtime property descriptor)
- AutoreloaderSurgeController.AutoreloaderSurgeState — DECLARES_PROPERTY → AutoreloaderSurgeController.AutoreloaderSurgeState.progress (Runtime property descriptor)
- AutoreloaderSurgeController.AutoreloaderSurgeState — INHERITS → AutoreloaderSurgeController.AutoreloaderSurgeState (Runtime class __bases__)
- AutoreloaderSurgeController.AutoreloaderSurgeState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- AutoreloaderSurgeController.IMechanicCommandsComponent — DECLARES_PROPERTY → AutoreloaderSurgeController.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- AutoreloaderSurgeController.IMechanicCommandsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- AutoreloaderSurgeController.IMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- AutoreloaderSurgeController.IMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- AutoreloaderSurgeController.IMechanicStatesComponent — DECLARES_METHOD → AutoreloaderSurgeController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- AutoreloaderSurgeController.IMechanicStatesComponent — DECLARES_PROPERTY → AutoreloaderSurgeController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- AutoreloaderSurgeController.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- AutoreloaderSurgeController.IMechanicState — DECLARES_METHOD → AutoreloaderSurgeController.IMechanicState.isTransition (Runtime class dictionary)
- AutoreloaderSurgeController.IMechanicState — INHERITS → __builtin__.object (Runtime class __bases__)
- AutoreloaderSurgeController.ReprInjector — DECLARES_METHOD → AutoreloaderSurgeController.ReprInjector.simple (Runtime class dictionary)
- AutoreloaderSurgeController.ReprInjector — DECLARES_METHOD → AutoreloaderSurgeController.ReprInjector.withParent (Runtime class dictionary)
- AutoreloaderSurgeController.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_METHOD → AutoreloaderSurgeController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent — DECLARES_PROPERTY → AutoreloaderSurgeController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- AutoreloaderSurgeController.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- AutoreloaderSurgeController.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- AutoreloaderSurgeController.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- AutoreloaderSurgeController.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- AutoreloaderSurgeController.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- AutoreloaderSurgeController.VehicleMechanicCommand — INHERITS → enum.Enum (Runtime class __bases__)
- AutoreloaderSurgeController.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- AutoreloaderSurgeController.VehicleMechanicKey — DECLARES_PROPERTY → AutoreloaderSurgeController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- AutoreloaderSurgeController.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- AutoreloaderSurgeController — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- AutoreloaderSurgeController — IMPORTS → BigWorld (Runtime module namespace reference)
- AutoreloaderSurgeController — IMPORTS → logging (Runtime module namespace reference)
- AutoreloaderSurgeController — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:32Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 77 relationships.
