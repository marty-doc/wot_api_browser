# ShellParamsSwitcherController runtime API

- Module: ShellParamsSwitcherController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:56Z
- Symbols: 82
- Resources: 0

## Runtime symbols

### ShellParamsSwitcherController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "DEFAULT_SHELL_PARAMS_SWITCHER_PARAMS", 
    "DEFAULT_SHELL_PARAMS_SWITCHER_STATE", 
    "IGunMechanicComponent", 
    "IMechanicCommandsComponent", 
    "IMechanicStatesComponent", 
    "ReprInjector", 
    "ShellParamsSwitcherAmmoState", 
    "ShellParamsSwitcherComponentParams", 
    "ShellParamsSwitcherController", 
    "ShellParamsSwitcherMechanicState", 
    "VehicleDynamicComponent", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createMechanicCommandsEvents", 
    "createMechanicPrefabSpawner", 
    "createShellParamsSwitcherStatesEvents", 
    "eventHandler", 
    "getVehicleDescrMechanicParams", 
    "typing"
  ]
}

### ShellParamsSwitcherController.DEFAULT_SHELL_PARAMS_SWITCHER_PARAMS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_ShellParamsSwitcherComponentParams__shellSubtypes", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams"
}

### ShellParamsSwitcherController.DEFAULT_SHELL_PARAMS_SWITCHER_STATE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_ShellParamsSwitcherMechanicState__mask", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__isActive", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__state", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__endTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__shellCD", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__params", 
      "type": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__lastActiveShotTimestamp", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__baseState", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState"
}

### ShellParamsSwitcherController.IGunMechanicComponent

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

### ShellParamsSwitcherController.IMechanicCommandsComponent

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

### ShellParamsSwitcherController.IMechanicCommandsComponent.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.IMechanicCommandsComponent"
}

### ShellParamsSwitcherController.IMechanicStatesComponent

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

### ShellParamsSwitcherController.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.IMechanicStatesComponent"
}

### ShellParamsSwitcherController.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.IMechanicStatesComponent"
}

### ShellParamsSwitcherController.ReprInjector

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

### ShellParamsSwitcherController.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.ReprInjector"
}

### ShellParamsSwitcherController.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.ReprInjector"
}

### ShellParamsSwitcherController.ShellParamsSwitcherAmmoState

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

### ShellParamsSwitcherController.ShellParamsSwitcherAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherAmmoState"
}

### ShellParamsSwitcherController.ShellParamsSwitcherComponentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "fromMechanicParams", 
    "shellSubtypes"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherComponentParams"
  ]
}

### ShellParamsSwitcherController.ShellParamsSwitcherComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherComponentParams"
}

### ShellParamsSwitcherController.ShellParamsSwitcherComponentParams.shellSubtypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherComponentParams"
}

### ShellParamsSwitcherController.ShellParamsSwitcherController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ShellParamsSwitcherController__updateMechanicState", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "commandsEvents", 
    "getComponentParams", 
    "getMechanicState", 
    "onCollectAmmoStates", 
    "onCurrentShellChanged", 
    "onDestroy", 
    "set_publicStatus", 
    "set_status", 
    "statesEvents", 
    "tryActivate", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### ShellParamsSwitcherController.ShellParamsSwitcherController._ShellParamsSwitcherController__updateMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

### ShellParamsSwitcherController.ShellParamsSwitcherController._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

### ShellParamsSwitcherController.ShellParamsSwitcherController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

### ShellParamsSwitcherController.ShellParamsSwitcherController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

### ShellParamsSwitcherController.ShellParamsSwitcherController._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

### ShellParamsSwitcherController.ShellParamsSwitcherController.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

### ShellParamsSwitcherController.ShellParamsSwitcherController.getComponentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

### ShellParamsSwitcherController.ShellParamsSwitcherController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

### ShellParamsSwitcherController.ShellParamsSwitcherController.onCollectAmmoStates

- Kind: method
- Signature: (self, ammoStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

### ShellParamsSwitcherController.ShellParamsSwitcherController.onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

### ShellParamsSwitcherController.ShellParamsSwitcherController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

### ShellParamsSwitcherController.ShellParamsSwitcherController.set_publicStatus

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

### ShellParamsSwitcherController.ShellParamsSwitcherController.set_status

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

### ShellParamsSwitcherController.ShellParamsSwitcherController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

### ShellParamsSwitcherController.ShellParamsSwitcherController.tryActivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

### ShellParamsSwitcherController.ShellParamsSwitcherController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

### ShellParamsSwitcherController.ShellParamsSwitcherMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "baseState", 
    "fromComponentStatus", 
    "isActive", 
    "isCritState", 
    "isNoAmmo", 
    "isTransition", 
    "lastActiveShotTimestamp", 
    "mechanicSubtype", 
    "state", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState"
  ]
}

### ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.baseState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherMechanicState"
}

### ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, status, publicStatus, params, shellCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherMechanicState"
}

### ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherMechanicState"
}

### ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.isCritState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherMechanicState"
}

### ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.isNoAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherMechanicState"
}

### ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherMechanicState"
}

### ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.lastActiveShotTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherMechanicState"
}

### ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.mechanicSubtype

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherMechanicState"
}

### ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherMechanicState"
}

### ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.timeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherMechanicState"
}

### ShellParamsSwitcherController.VehicleDynamicComponent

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

### ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleMechanicCommand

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

### ShellParamsSwitcherController.VehicleMechanicKey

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

### ShellParamsSwitcherController.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.VehicleMechanicKey"
}

### ShellParamsSwitcherController.VehicleMechanicKeys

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

### ShellParamsSwitcherController.createMechanicCommandsEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ShellParamsSwitcherController.createMechanicPrefabSpawner

- Kind: function
- Signature: (vehicle, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ShellParamsSwitcherController.createShellParamsSwitcherStatesEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ShellParamsSwitcherController.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ShellParamsSwitcherController.getVehicleDescrMechanicParams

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

- ShellParamsSwitcherController.IGunMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- ShellParamsSwitcherController.IGunMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- ShellParamsSwitcherController.IMechanicCommandsComponent — DECLARES_PROPERTY → ShellParamsSwitcherController.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- ShellParamsSwitcherController.IMechanicCommandsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- ShellParamsSwitcherController.IMechanicStatesComponent — DECLARES_METHOD → ShellParamsSwitcherController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- ShellParamsSwitcherController.IMechanicStatesComponent — DECLARES_PROPERTY → ShellParamsSwitcherController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- ShellParamsSwitcherController.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- ShellParamsSwitcherController.ReprInjector — DECLARES_METHOD → ShellParamsSwitcherController.ReprInjector.simple (Runtime class dictionary)
- ShellParamsSwitcherController.ReprInjector — DECLARES_METHOD → ShellParamsSwitcherController.ReprInjector.withParent (Runtime class dictionary)
- ShellParamsSwitcherController.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- ShellParamsSwitcherController.ShellParamsSwitcherAmmoState — DECLARES_METHOD → ShellParamsSwitcherController.ShellParamsSwitcherAmmoState.getAmmoMode (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- ShellParamsSwitcherController.ShellParamsSwitcherComponentParams — DECLARES_METHOD → ShellParamsSwitcherController.ShellParamsSwitcherComponentParams.fromMechanicParams (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherComponentParams — DECLARES_PROPERTY → ShellParamsSwitcherController.ShellParamsSwitcherComponentParams.shellSubtypes (Runtime property descriptor)
- ShellParamsSwitcherController.ShellParamsSwitcherComponentParams — INHERITS → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherComponentParams (Runtime class __bases__)
- ShellParamsSwitcherController.ShellParamsSwitcherController — DECLARES_METHOD → ShellParamsSwitcherController.ShellParamsSwitcherController._ShellParamsSwitcherController__updateMechanicState (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController — DECLARES_METHOD → ShellParamsSwitcherController.ShellParamsSwitcherController._collectComponentParams (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController — DECLARES_METHOD → ShellParamsSwitcherController.ShellParamsSwitcherController._onAppearanceReady (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController — DECLARES_METHOD → ShellParamsSwitcherController.ShellParamsSwitcherController._onComponentAppearanceUpdate (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController — DECLARES_METHOD → ShellParamsSwitcherController.ShellParamsSwitcherController._onComponentAvatarUpdate (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController — DECLARES_METHOD → ShellParamsSwitcherController.ShellParamsSwitcherController.getComponentParams (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController — DECLARES_METHOD → ShellParamsSwitcherController.ShellParamsSwitcherController.getMechanicState (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController — DECLARES_METHOD → ShellParamsSwitcherController.ShellParamsSwitcherController.onCollectAmmoStates (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController — DECLARES_METHOD → ShellParamsSwitcherController.ShellParamsSwitcherController.onCurrentShellChanged (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController — DECLARES_METHOD → ShellParamsSwitcherController.ShellParamsSwitcherController.onDestroy (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController — DECLARES_METHOD → ShellParamsSwitcherController.ShellParamsSwitcherController.set_publicStatus (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController — DECLARES_METHOD → ShellParamsSwitcherController.ShellParamsSwitcherController.set_status (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController — DECLARES_METHOD → ShellParamsSwitcherController.ShellParamsSwitcherController.tryActivate (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController — DECLARES_PROPERTY → ShellParamsSwitcherController.ShellParamsSwitcherController.commandsEvents (Runtime property descriptor)
- ShellParamsSwitcherController.ShellParamsSwitcherController — DECLARES_PROPERTY → ShellParamsSwitcherController.ShellParamsSwitcherController.statesEvents (Runtime property descriptor)
- ShellParamsSwitcherController.ShellParamsSwitcherController — DECLARES_PROPERTY → ShellParamsSwitcherController.ShellParamsSwitcherController.vehicleMechanicKey (Runtime property descriptor)
- ShellParamsSwitcherController.ShellParamsSwitcherController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- ShellParamsSwitcherController.ShellParamsSwitcherController — INHERITS → vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent (Runtime class __bases__)
- ShellParamsSwitcherController.ShellParamsSwitcherController — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- ShellParamsSwitcherController.ShellParamsSwitcherController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- ShellParamsSwitcherController.ShellParamsSwitcherMechanicState — DECLARES_METHOD → ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.fromComponentStatus (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherMechanicState — DECLARES_METHOD → ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.isCritState (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherMechanicState — DECLARES_METHOD → ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.isNoAmmo (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherMechanicState — DECLARES_METHOD → ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.isTransition (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherMechanicState — DECLARES_METHOD → ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.timeLeft (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherMechanicState — DECLARES_PROPERTY → ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.baseState (Runtime property descriptor)
- ShellParamsSwitcherController.ShellParamsSwitcherMechanicState — DECLARES_PROPERTY → ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.isActive (Runtime property descriptor)
- ShellParamsSwitcherController.ShellParamsSwitcherMechanicState — DECLARES_PROPERTY → ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.lastActiveShotTimestamp (Runtime property descriptor)
- ShellParamsSwitcherController.ShellParamsSwitcherMechanicState — DECLARES_PROPERTY → ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.mechanicSubtype (Runtime property descriptor)
- ShellParamsSwitcherController.ShellParamsSwitcherMechanicState — DECLARES_PROPERTY → ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.state (Runtime property descriptor)
- ShellParamsSwitcherController.ShellParamsSwitcherMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState (Runtime class __bases__)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_METHOD → ShellParamsSwitcherController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent — DECLARES_PROPERTY → ShellParamsSwitcherController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- ShellParamsSwitcherController.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ShellParamsSwitcherController.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- ShellParamsSwitcherController.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- ShellParamsSwitcherController.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- ShellParamsSwitcherController.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- ShellParamsSwitcherController.VehicleMechanicCommand — INHERITS → enum.Enum (Runtime class __bases__)
- ShellParamsSwitcherController.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- ShellParamsSwitcherController.VehicleMechanicKey — DECLARES_PROPERTY → ShellParamsSwitcherController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- ShellParamsSwitcherController.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- ShellParamsSwitcherController — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams (Instance found in module global namespace)
- ShellParamsSwitcherController — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState (Instance found in module global namespace)
- ShellParamsSwitcherController — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:56Z | runtime_introspection | Read-only REPL inventory: 82 symbols and 85 relationships.
