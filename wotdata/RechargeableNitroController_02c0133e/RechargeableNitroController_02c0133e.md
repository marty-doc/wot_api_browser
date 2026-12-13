# RechargeableNitroController runtime API

- Module: RechargeableNitroController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:32Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### RechargeableNitroController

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
    "RECHARGEABLE_NITRO_STATE", 
    "RechargeableNitroController", 
    "RechargeableNitroParams", 
    "RechargeableNitroState", 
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
    "getVehicleDescrMechanicParams", 
    "typing"
  ]
}

### RechargeableNitroController.IMechanicCommandsComponent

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

### RechargeableNitroController.IMechanicCommandsComponent.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RechargeableNitroController.IMechanicCommandsComponent"
}

### RechargeableNitroController.IMechanicComponent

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

### RechargeableNitroController.IMechanicState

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

### RechargeableNitroController.IMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.IMechanicState"
}

### RechargeableNitroController.IMechanicStatesComponent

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

### RechargeableNitroController.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.IMechanicStatesComponent"
}

### RechargeableNitroController.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RechargeableNitroController.IMechanicStatesComponent"
}

### RechargeableNitroController.RECHARGEABLE_NITRO_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ACTIVE", 
    "ACTIVE_STATES", 
    "DEPLETING", 
    "DEPLOYING", 
    "DISABLED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "PRIMED", 
    "READY", 
    "READY_STATES", 
    "toString"
  ], 
  "bases": []
}

### RechargeableNitroController.RECHARGEABLE_NITRO_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.RECHARGEABLE_NITRO_STATE"
}

### RechargeableNitroController.RechargeableNitroController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "alternateOnState", 
    "commandsEvents", 
    "getMechanicState", 
    "onDestroy", 
    "set_stateStatus", 
    "statesEvents", 
    "tryActivate", 
    "tryDeactivate", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### RechargeableNitroController.RechargeableNitroController._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

### RechargeableNitroController.RechargeableNitroController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

### RechargeableNitroController.RechargeableNitroController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

### RechargeableNitroController.RechargeableNitroController.alternateOnState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

### RechargeableNitroController.RechargeableNitroController.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

### RechargeableNitroController.RechargeableNitroController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

### RechargeableNitroController.RechargeableNitroController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

### RechargeableNitroController.RechargeableNitroController.set_stateStatus

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

### RechargeableNitroController.RechargeableNitroController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

### RechargeableNitroController.RechargeableNitroController.tryActivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

### RechargeableNitroController.RechargeableNitroController.tryDeactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

### RechargeableNitroController.RechargeableNitroController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

### RechargeableNitroController.RechargeableNitroParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_RechargeableNitroParams__applyMulModifier", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "addMaxSpeedForwardBonus", 
    "addRotationSpeedBonus", 
    "cooldown", 
    "deployTime", 
    "duration", 
    "getDefaultMechanicsMiscAttributes", 
    "impulse", 
    "reloadTime", 
    "threshold"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

### RechargeableNitroController.RechargeableNitroParams._RechargeableNitroParams__applyMulModifier

- Kind: method
- Signature: (self, modifierType, modifierName, bonusValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.RechargeableNitroParams"
}

### RechargeableNitroController.RechargeableNitroParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.RechargeableNitroParams"
}

### RechargeableNitroController.RechargeableNitroParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.RechargeableNitroParams"
}

### RechargeableNitroController.RechargeableNitroParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.RechargeableNitroParams"
}

### RechargeableNitroController.RechargeableNitroState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "fromComponentStatus", 
    "isTransition", 
    "progress", 
    "timeLeft"
  ], 
  "bases": [
    "RechargeableNitroController.RechargeableNitroState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### RechargeableNitroController.RechargeableNitroState.fromComponentStatus

- Kind: method
- Signature: (cls, status, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.RechargeableNitroState"
}

### RechargeableNitroController.RechargeableNitroState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.RechargeableNitroState"
}

### RechargeableNitroController.RechargeableNitroState.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RechargeableNitroController.RechargeableNitroState"
}

### RechargeableNitroController.RechargeableNitroState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RechargeableNitroController.RechargeableNitroState"
}

### RechargeableNitroController.ReprInjector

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

### RechargeableNitroController.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.ReprInjector"
}

### RechargeableNitroController.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.ReprInjector"
}

### RechargeableNitroController.VehicleDynamicComponent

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

### RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleMechanicCommand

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

### RechargeableNitroController.VehicleMechanicKey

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

### RechargeableNitroController.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RechargeableNitroController.VehicleMechanicKey"
}

### RechargeableNitroController.VehicleMechanicKeys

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

### RechargeableNitroController.createMechanicCommandsEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### RechargeableNitroController.createMechanicPrefabSpawner

- Kind: function
- Signature: (vehicle, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### RechargeableNitroController.createMechanicStatesEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### RechargeableNitroController.getVehicleDescrMechanicParams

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

- RechargeableNitroController.IMechanicCommandsComponent — DECLARES_PROPERTY → RechargeableNitroController.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- RechargeableNitroController.IMechanicCommandsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- RechargeableNitroController.IMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- RechargeableNitroController.IMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- RechargeableNitroController.IMechanicStatesComponent — DECLARES_METHOD → RechargeableNitroController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- RechargeableNitroController.IMechanicStatesComponent — DECLARES_PROPERTY → RechargeableNitroController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- RechargeableNitroController.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- RechargeableNitroController.IMechanicState — DECLARES_METHOD → RechargeableNitroController.IMechanicState.isTransition (Runtime class dictionary)
- RechargeableNitroController.IMechanicState — INHERITS → __builtin__.object (Runtime class __bases__)
- RechargeableNitroController.RECHARGEABLE_NITRO_STATE — DECLARES_METHOD → RechargeableNitroController.RECHARGEABLE_NITRO_STATE.toString (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroController — DECLARES_METHOD → RechargeableNitroController.RechargeableNitroController._collectComponentParams (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroController — DECLARES_METHOD → RechargeableNitroController.RechargeableNitroController._onAppearanceReady (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroController — DECLARES_METHOD → RechargeableNitroController.RechargeableNitroController._onComponentAppearanceUpdate (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroController — DECLARES_METHOD → RechargeableNitroController.RechargeableNitroController.alternateOnState (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroController — DECLARES_METHOD → RechargeableNitroController.RechargeableNitroController.getMechanicState (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroController — DECLARES_METHOD → RechargeableNitroController.RechargeableNitroController.onDestroy (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroController — DECLARES_METHOD → RechargeableNitroController.RechargeableNitroController.set_stateStatus (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroController — DECLARES_METHOD → RechargeableNitroController.RechargeableNitroController.tryActivate (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroController — DECLARES_METHOD → RechargeableNitroController.RechargeableNitroController.tryDeactivate (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroController — DECLARES_PROPERTY → RechargeableNitroController.RechargeableNitroController.commandsEvents (Runtime property descriptor)
- RechargeableNitroController.RechargeableNitroController — DECLARES_PROPERTY → RechargeableNitroController.RechargeableNitroController.statesEvents (Runtime property descriptor)
- RechargeableNitroController.RechargeableNitroController — DECLARES_PROPERTY → RechargeableNitroController.RechargeableNitroController.vehicleMechanicKey (Runtime property descriptor)
- RechargeableNitroController.RechargeableNitroController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- RechargeableNitroController.RechargeableNitroController — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- RechargeableNitroController.RechargeableNitroController — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- RechargeableNitroController.RechargeableNitroController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- RechargeableNitroController.RechargeableNitroParams — DECLARES_METHOD → RechargeableNitroController.RechargeableNitroParams._RechargeableNitroParams__applyMulModifier (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroParams — DECLARES_METHOD → RechargeableNitroController.RechargeableNitroParams._applyMechanicsAttrs (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroParams — DECLARES_METHOD → RechargeableNitroController.RechargeableNitroParams._readMechanicsParams (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroParams — DECLARES_METHOD → RechargeableNitroController.RechargeableNitroParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroParams — INHERITS → items.components.shared_components.MechanicsParams (Runtime class __bases__)
- RechargeableNitroController.RechargeableNitroState — DECLARES_METHOD → RechargeableNitroController.RechargeableNitroState.fromComponentStatus (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroState — DECLARES_METHOD → RechargeableNitroController.RechargeableNitroState.isTransition (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroState — DECLARES_PROPERTY → RechargeableNitroController.RechargeableNitroState.progress (Runtime property descriptor)
- RechargeableNitroController.RechargeableNitroState — DECLARES_PROPERTY → RechargeableNitroController.RechargeableNitroState.timeLeft (Runtime property descriptor)
- RechargeableNitroController.RechargeableNitroState — INHERITS → RechargeableNitroController.RechargeableNitroState (Runtime class __bases__)
- RechargeableNitroController.RechargeableNitroState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- RechargeableNitroController.ReprInjector — DECLARES_METHOD → RechargeableNitroController.ReprInjector.simple (Runtime class dictionary)
- RechargeableNitroController.ReprInjector — DECLARES_METHOD → RechargeableNitroController.ReprInjector.withParent (Runtime class dictionary)
- RechargeableNitroController.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_METHOD → RechargeableNitroController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent — DECLARES_PROPERTY → RechargeableNitroController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- RechargeableNitroController.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- RechargeableNitroController.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- RechargeableNitroController.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- RechargeableNitroController.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- RechargeableNitroController.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- RechargeableNitroController.VehicleMechanicCommand — INHERITS → enum.Enum (Runtime class __bases__)
- RechargeableNitroController.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- RechargeableNitroController.VehicleMechanicKey — DECLARES_PROPERTY → RechargeableNitroController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- RechargeableNitroController.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- RechargeableNitroController — IMPORTS → BigWorld (Runtime module namespace reference)
- RechargeableNitroController — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:32Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 78 relationships.
