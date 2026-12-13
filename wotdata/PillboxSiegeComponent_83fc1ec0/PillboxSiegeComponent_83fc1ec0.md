# PillboxSiegeComponent runtime API

- Module: PillboxSiegeComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:19Z
- Symbols: 85
- Resources: 0

## Runtime symbols

### PillboxSiegeComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "BigWorld", 
    "IMechanicCommandsComponent", 
    "IMechanicCommandsEvents", 
    "IMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "IMechanicStatesEvents", 
    "Input", 
    "PillboxSiegeComponent", 
    "PillboxSiegeModeState", 
    "PlayerVehicleInputPredicate", 
    "ReprInjector", 
    "TriggerEvent", 
    "VEHICLE_SIEGE_STATE", 
    "VehicleDynamicComponent", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "_logger", 
    "absolute_import", 
    "createMechanicCommandsEvents", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "division", 
    "ifObservedVehicle", 
    "ifPlayerVehicle", 
    "logging", 
    "namedtuple", 
    "weakref"
  ]
}

### PillboxSiegeComponent.IMechanicCommandsComponent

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

### PillboxSiegeComponent.IMechanicCommandsComponent.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PillboxSiegeComponent.IMechanicCommandsComponent"
}

### PillboxSiegeComponent.IMechanicCommandsEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic"
  ]
}

### PillboxSiegeComponent.IMechanicComponent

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

### PillboxSiegeComponent.IMechanicState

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

### PillboxSiegeComponent.IMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.IMechanicState"
}

### PillboxSiegeComponent.IMechanicStatesComponent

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

### PillboxSiegeComponent.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.IMechanicStatesComponent"
}

### PillboxSiegeComponent.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PillboxSiegeComponent.IMechanicStatesComponent"
}

### PillboxSiegeComponent.IMechanicStatesEvents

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

### PillboxSiegeComponent.PillboxSiegeComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "DURATION", 
    "HOLD_ACTION_NAME", 
    "HOLD_TIME", 
    "PBS_PROFILE_NAME", 
    "TAP_ACTION_NAME", 
    "TAP_TIME", 
    "_PillboxSiegeComponent__attachInput", 
    "_PillboxSiegeComponent__detachInput", 
    "_PillboxSiegeComponent__notifyStateChange", 
    "_PillboxSiegeComponent__onHoldCanceled", 
    "_PillboxSiegeComponent__onHoldCompleted", 
    "_PillboxSiegeComponent__onHoldStarted", 
    "_PillboxSiegeComponent__onTapCanceled", 
    "_PillboxSiegeComponent__onTapCompleted", 
    "_onAppearanceReady", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "commandsEvents", 
    "getMechanicState", 
    "onDestroy", 
    "set_publicStatus", 
    "set_status", 
    "statesEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__attachInput

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

### PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__detachInput

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

### PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__notifyStateChange

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

### PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__onHoldCanceled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

### PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__onHoldCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

### PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__onHoldStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

### PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__onTapCanceled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

### PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__onTapCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

### PillboxSiegeComponent.PillboxSiegeComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

### PillboxSiegeComponent.PillboxSiegeComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

### PillboxSiegeComponent.PillboxSiegeComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

### PillboxSiegeComponent.PillboxSiegeComponent.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

### PillboxSiegeComponent.PillboxSiegeComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

### PillboxSiegeComponent.PillboxSiegeComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

### PillboxSiegeComponent.PillboxSiegeComponent.set_publicStatus

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

### PillboxSiegeComponent.PillboxSiegeComponent.set_status

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

### PillboxSiegeComponent.PillboxSiegeComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

### PillboxSiegeComponent.PillboxSiegeComponent.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

### PillboxSiegeComponent.PillboxSiegeModeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "isStateSwitching", 
    "isTransition", 
    "progress", 
    "timeLeft", 
    "toSiegeState"
  ], 
  "bases": [
    "PillboxSiegeComponent.PillboxSiegeModeState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### PillboxSiegeComponent.PillboxSiegeModeState.isStateSwitching

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PillboxSiegeComponent.PillboxSiegeModeState"
}

### PillboxSiegeComponent.PillboxSiegeModeState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeModeState"
}

### PillboxSiegeComponent.PillboxSiegeModeState.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PillboxSiegeComponent.PillboxSiegeModeState"
}

### PillboxSiegeComponent.PillboxSiegeModeState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PillboxSiegeComponent.PillboxSiegeModeState"
}

### PillboxSiegeComponent.PillboxSiegeModeState.toSiegeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeModeState"
}

### PillboxSiegeComponent.PlayerVehicleInputPredicate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### PillboxSiegeComponent.ReprInjector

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

### PillboxSiegeComponent.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.ReprInjector"
}

### PillboxSiegeComponent.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.ReprInjector"
}

### PillboxSiegeComponent.TriggerEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  Started

  Canceled

  Completed

  OnProcess

  Triggered

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "Canceled", 
    "Completed", 
    "OnProcess", 
    "Started", 
    "Triggered", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### PillboxSiegeComponent.TriggerEvent.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PillboxSiegeComponent.TriggerEvent"
}

### PillboxSiegeComponent.VEHICLE_SIEGE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

### PillboxSiegeComponent.VEHICLE_SIEGE_STATE.getMode

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VEHICLE_SIEGE_STATE"
}

### PillboxSiegeComponent.VEHICLE_SIEGE_STATE.isEnabled

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VEHICLE_SIEGE_STATE"
}

### PillboxSiegeComponent.VEHICLE_SIEGE_STATE.toString

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VEHICLE_SIEGE_STATE"
}

### PillboxSiegeComponent.VehicleDynamicComponent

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

### PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

### PillboxSiegeComponent.VehicleMechanicCommand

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

### PillboxSiegeComponent.VehicleMechanicKey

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

### PillboxSiegeComponent.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PillboxSiegeComponent.VehicleMechanicKey"
}

### PillboxSiegeComponent.VehicleMechanicKeys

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

### PillboxSiegeComponent._logger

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

### PillboxSiegeComponent.createMechanicCommandsEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### PillboxSiegeComponent.createMechanicPrefabSpawner

- Kind: function
- Signature: (vehicle, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### PillboxSiegeComponent.createMechanicStatesEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### PillboxSiegeComponent.ifObservedVehicle

- Kind: function
- Signature: (method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### PillboxSiegeComponent.ifPlayerVehicle

- Kind: function
- Signature: (method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### PillboxSiegeComponent.namedtuple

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

- PillboxSiegeComponent.IMechanicCommandsComponent — DECLARES_PROPERTY → PillboxSiegeComponent.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- PillboxSiegeComponent.IMechanicCommandsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- PillboxSiegeComponent.IMechanicCommandsEvents — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- PillboxSiegeComponent.IMechanicCommandsEvents — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic (Runtime class __bases__)
- PillboxSiegeComponent.IMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- PillboxSiegeComponent.IMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- PillboxSiegeComponent.IMechanicStatesComponent — DECLARES_METHOD → PillboxSiegeComponent.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- PillboxSiegeComponent.IMechanicStatesComponent — DECLARES_PROPERTY → PillboxSiegeComponent.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- PillboxSiegeComponent.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- PillboxSiegeComponent.IMechanicStatesEvents — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- PillboxSiegeComponent.IMechanicStatesEvents — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic (Runtime class __bases__)
- PillboxSiegeComponent.IMechanicState — DECLARES_METHOD → PillboxSiegeComponent.IMechanicState.isTransition (Runtime class dictionary)
- PillboxSiegeComponent.IMechanicState — INHERITS → __builtin__.object (Runtime class __bases__)
- PillboxSiegeComponent.PillboxSiegeComponent — DECLARES_METHOD → PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__attachInput (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent — DECLARES_METHOD → PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__detachInput (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent — DECLARES_METHOD → PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__notifyStateChange (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent — DECLARES_METHOD → PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__onHoldCanceled (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent — DECLARES_METHOD → PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__onHoldCompleted (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent — DECLARES_METHOD → PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__onHoldStarted (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent — DECLARES_METHOD → PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__onTapCanceled (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent — DECLARES_METHOD → PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__onTapCompleted (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent — DECLARES_METHOD → PillboxSiegeComponent.PillboxSiegeComponent._onAppearanceReady (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent — DECLARES_METHOD → PillboxSiegeComponent.PillboxSiegeComponent._onAvatarReady (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent — DECLARES_METHOD → PillboxSiegeComponent.PillboxSiegeComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent — DECLARES_METHOD → PillboxSiegeComponent.PillboxSiegeComponent.getMechanicState (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent — DECLARES_METHOD → PillboxSiegeComponent.PillboxSiegeComponent.onDestroy (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent — DECLARES_METHOD → PillboxSiegeComponent.PillboxSiegeComponent.set_publicStatus (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent — DECLARES_METHOD → PillboxSiegeComponent.PillboxSiegeComponent.set_status (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent — DECLARES_PROPERTY → PillboxSiegeComponent.PillboxSiegeComponent.commandsEvents (Runtime property descriptor)
- PillboxSiegeComponent.PillboxSiegeComponent — DECLARES_PROPERTY → PillboxSiegeComponent.PillboxSiegeComponent.statesEvents (Runtime property descriptor)
- PillboxSiegeComponent.PillboxSiegeComponent — DECLARES_PROPERTY → PillboxSiegeComponent.PillboxSiegeComponent.vehicleMechanicKey (Runtime property descriptor)
- PillboxSiegeComponent.PillboxSiegeComponent — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- PillboxSiegeComponent.PillboxSiegeComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- PillboxSiegeComponent.PillboxSiegeComponent — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- PillboxSiegeComponent.PillboxSiegeComponent — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- PillboxSiegeComponent.PillboxSiegeModeState — DECLARES_METHOD → PillboxSiegeComponent.PillboxSiegeModeState.isTransition (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeModeState — DECLARES_METHOD → PillboxSiegeComponent.PillboxSiegeModeState.toSiegeState (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeModeState — DECLARES_PROPERTY → PillboxSiegeComponent.PillboxSiegeModeState.isStateSwitching (Runtime property descriptor)
- PillboxSiegeComponent.PillboxSiegeModeState — DECLARES_PROPERTY → PillboxSiegeComponent.PillboxSiegeModeState.progress (Runtime property descriptor)
- PillboxSiegeComponent.PillboxSiegeModeState — DECLARES_PROPERTY → PillboxSiegeComponent.PillboxSiegeModeState.timeLeft (Runtime property descriptor)
- PillboxSiegeComponent.PillboxSiegeModeState — INHERITS → PillboxSiegeComponent.PillboxSiegeModeState (Runtime class __bases__)
- PillboxSiegeComponent.PillboxSiegeModeState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- PillboxSiegeComponent.PlayerVehicleInputPredicate — INHERITS → __builtin__.object (Runtime class __bases__)
- PillboxSiegeComponent.ReprInjector — DECLARES_METHOD → PillboxSiegeComponent.ReprInjector.simple (Runtime class dictionary)
- PillboxSiegeComponent.ReprInjector — DECLARES_METHOD → PillboxSiegeComponent.ReprInjector.withParent (Runtime class dictionary)
- PillboxSiegeComponent.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- PillboxSiegeComponent.TriggerEvent — DECLARES_PROPERTY → PillboxSiegeComponent.TriggerEvent.name (Runtime property descriptor)
- PillboxSiegeComponent.TriggerEvent — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- PillboxSiegeComponent.VEHICLE_SIEGE_STATE — DECLARES_METHOD → PillboxSiegeComponent.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- PillboxSiegeComponent.VEHICLE_SIEGE_STATE — DECLARES_METHOD → PillboxSiegeComponent.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- PillboxSiegeComponent.VEHICLE_SIEGE_STATE — DECLARES_METHOD → PillboxSiegeComponent.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_METHOD → PillboxSiegeComponent.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent — DECLARES_PROPERTY → PillboxSiegeComponent.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- PillboxSiegeComponent.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- PillboxSiegeComponent.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- PillboxSiegeComponent.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- PillboxSiegeComponent.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- PillboxSiegeComponent.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- PillboxSiegeComponent.VehicleMechanicCommand — INHERITS → enum.Enum (Runtime class __bases__)
- PillboxSiegeComponent.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- PillboxSiegeComponent.VehicleMechanicKey — DECLARES_PROPERTY → PillboxSiegeComponent.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- PillboxSiegeComponent.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- PillboxSiegeComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- PillboxSiegeComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- PillboxSiegeComponent — IMPORTS → Input (Runtime module namespace reference)
- PillboxSiegeComponent — IMPORTS → logging (Runtime module namespace reference)
- PillboxSiegeComponent — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:19Z | runtime_introspection | Read-only REPL inventory: 85 symbols and 92 relationships.
