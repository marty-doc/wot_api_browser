# BustleFeedController runtime API

- Module: BustleFeedController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:07Z
- Symbols: 99
- Resources: 0

## Runtime symbols

### BustleFeedController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BUSTLE_FEED_STATE", 
    "BUSTLE_FEED_SWITCH_ACCESS", 
    "BigWorld", 
    "BustleFeedAmmoState", 
    "BustleFeedComponentParams", 
    "BustleFeedController", 
    "BustleFeedState", 
    "DEFAULT_BUSTLE_FEED_PARAMS", 
    "IMechanicCommandsComponent", 
    "IMechanicComponent", 
    "IMechanicStatesComponent", 
    "PlayerVehicleInputPredicate", 
    "ReprInjector", 
    "ShotParams", 
    "VehicleDynamicComponent", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createBustleFeedStatesEvents", 
    "createMechanicCommandsEvents", 
    "createMechanicPrefabSpawner", 
    "createMechanicSingleInput", 
    "division", 
    "eventHandler", 
    "getVehicleDescrMechanicParams", 
    "ifAppearanceReady", 
    "ifObservedVehicle", 
    "ifPlayerVehicle", 
    "typing", 
    "weakref"
  ]
}

### BustleFeedController.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### BustleFeedController.BUSTLE_FEED_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVATION", 
    "ACTIVE", 
    "DEACTIVATION", 
    "INACTIVE", 
    "_STATE_TO_NAME", 
    "toString"
  ], 
  "bases": []
}

### BustleFeedController.BUSTLE_FEED_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BUSTLE_FEED_STATE"
}

### BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "LOCKED", 
    "fromData", 
    "isDisabled", 
    "isLocked"
  ], 
  "bases": []
}

### BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS.fromData

- Kind: method
- Signature: (isLocked=False, isDisabled=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS"
}

### BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS.isDisabled

- Kind: method
- Signature: (status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS"
}

### BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS.isLocked

- Kind: method
- Signature: (status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS"
}

### BustleFeedController.BustleFeedAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BustleFeedAmmoState__canChangeCurrentShell", 
    "canChangeVehicleSetting", 
    "getAmmoMode", 
    "getShellReloadTimes"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

### BustleFeedController.BustleFeedAmmoState._BustleFeedAmmoState__canChangeCurrentShell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedAmmoState"
}

### BustleFeedController.BustleFeedAmmoState.canChangeVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedAmmoState"
}

### BustleFeedController.BustleFeedAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedAmmoState"
}

### BustleFeedController.BustleFeedAmmoState.getShellReloadTimes

- Kind: method
- Signature: (self, currShell, shellChangeTime, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedAmmoState"
}

### BustleFeedController.BustleFeedComponentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "activationTime", 
    "fromMechanicParams", 
    "modifiedShells", 
    "shotReloadFactor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BustleFeedController.BustleFeedComponentParams.activationTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedComponentParams"
}

### BustleFeedController.BustleFeedComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedComponentParams"
}

### BustleFeedController.BustleFeedComponentParams.modifiedShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedComponentParams"
}

### BustleFeedController.BustleFeedComponentParams.shotReloadFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedComponentParams"
}

### BustleFeedController.BustleFeedController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_BustleFeedController__updateVehicleGunReloadTime", 
    "_INPUT_ACTION_NAME", 
    "_INPUT_PROFILE_NAME", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "commandsEvents", 
    "getComponentParams", 
    "getMechanicState", 
    "getVariableStorageGO", 
    "onCollectAmmoStates", 
    "onCollectShotParams", 
    "onDestroy", 
    "onObserverVehicleDataUpdated", 
    "setVariableStorageGO", 
    "set_reloadStatus", 
    "set_status", 
    "startBustleReload", 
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

### BustleFeedController.BustleFeedController._BustleFeedController__updateVehicleGunReloadTime

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedController._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedController._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedController._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedController.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedController.getComponentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedController.getVariableStorageGO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedController.onCollectAmmoStates

- Kind: method
- Signature: (self, ammoStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedController.onCollectShotParams

- Kind: method
- Signature: (self, shotParamsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedController.onObserverVehicleDataUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedController.setVariableStorageGO

- Kind: method
- Signature: (self, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedController.set_reloadStatus

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedController.set_status

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedController.startBustleReload

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedController.tryActivate

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "isSwitchState", 
    "isTransition", 
    "progress", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### BustleFeedController.BustleFeedState.isSwitchState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedState"
}

### BustleFeedController.BustleFeedState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedState"
}

### BustleFeedController.BustleFeedState.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedState"
}

### BustleFeedController.BustleFeedState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedState"
}

### BustleFeedController.DEFAULT_BUSTLE_FEED_PARAMS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_BustleFeedComponentParams__activationTime", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BustleFeedComponentParams__shotReloadFactor", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_BustleFeedComponentParams__modifiedShells", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams"
}

### BustleFeedController.IMechanicCommandsComponent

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

### BustleFeedController.IMechanicCommandsComponent.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.IMechanicCommandsComponent"
}

### BustleFeedController.IMechanicComponent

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

### BustleFeedController.IMechanicStatesComponent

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

### BustleFeedController.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.IMechanicStatesComponent"
}

### BustleFeedController.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.IMechanicStatesComponent"
}

### BustleFeedController.PlayerVehicleInputPredicate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_hasBattleStarted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BustleFeedController.PlayerVehicleInputPredicate._hasBattleStarted

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.PlayerVehicleInputPredicate"
}

### BustleFeedController.ReprInjector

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

### BustleFeedController.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.ReprInjector"
}

### BustleFeedController.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.ReprInjector"
}

### BustleFeedController.ShotParams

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

### BustleFeedController.VehicleDynamicComponent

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

### BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleMechanicCommand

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

### BustleFeedController.VehicleMechanicKey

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

### BustleFeedController.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.VehicleMechanicKey"
}

### BustleFeedController.VehicleMechanicKeys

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

### BustleFeedController.createBustleFeedStatesEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BustleFeedController.createMechanicCommandsEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BustleFeedController.createMechanicPrefabSpawner

- Kind: function
- Signature: (vehicle, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BustleFeedController.createMechanicSingleInput

- Kind: function
- Signature: (component, profileName, actionName, inputCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BustleFeedController.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BustleFeedController.getVehicleDescrMechanicParams

- Kind: function
- Signature: (vehicleDescriptor, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BustleFeedController.ifAppearanceReady

- Kind: function
- Signature: (method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BustleFeedController.ifObservedVehicle

- Kind: function
- Signature: (method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BustleFeedController.ifPlayerVehicle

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

- BustleFeedController.BUSTLE_FEED_STATE — DECLARES_METHOD → BustleFeedController.BUSTLE_FEED_STATE.toString (Runtime class dictionary)
- BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS — DECLARES_METHOD → BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS.fromData (Runtime class dictionary)
- BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS — DECLARES_METHOD → BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS.isDisabled (Runtime class dictionary)
- BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS — DECLARES_METHOD → BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS.isLocked (Runtime class dictionary)
- BustleFeedController.BustleFeedAmmoState — DECLARES_METHOD → BustleFeedController.BustleFeedAmmoState._BustleFeedAmmoState__canChangeCurrentShell (Runtime class dictionary)
- BustleFeedController.BustleFeedAmmoState — DECLARES_METHOD → BustleFeedController.BustleFeedAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- BustleFeedController.BustleFeedAmmoState — DECLARES_METHOD → BustleFeedController.BustleFeedAmmoState.getAmmoMode (Runtime class dictionary)
- BustleFeedController.BustleFeedAmmoState — DECLARES_METHOD → BustleFeedController.BustleFeedAmmoState.getShellReloadTimes (Runtime class dictionary)
- BustleFeedController.BustleFeedAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- BustleFeedController.BustleFeedComponentParams — DECLARES_METHOD → BustleFeedController.BustleFeedComponentParams.fromMechanicParams (Runtime class dictionary)
- BustleFeedController.BustleFeedComponentParams — DECLARES_PROPERTY → BustleFeedController.BustleFeedComponentParams.activationTime (Runtime property descriptor)
- BustleFeedController.BustleFeedComponentParams — DECLARES_PROPERTY → BustleFeedController.BustleFeedComponentParams.modifiedShells (Runtime property descriptor)
- BustleFeedController.BustleFeedComponentParams — DECLARES_PROPERTY → BustleFeedController.BustleFeedComponentParams.shotReloadFactor (Runtime property descriptor)
- BustleFeedController.BustleFeedComponentParams — INHERITS → __builtin__.object (Runtime class __bases__)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController._BustleFeedController__updateVehicleGunReloadTime (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController._collectComponentParams (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController._onAppearanceReady (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController._onAvatarReady (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController._onComponentAppearanceUpdate (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController._onComponentAvatarUpdate (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.getComponentParams (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.getMechanicState (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.getVariableStorageGO (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.onCollectAmmoStates (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.onCollectShotParams (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.onDestroy (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.onObserverVehicleDataUpdated (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.setVariableStorageGO (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.set_reloadStatus (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.set_status (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.startBustleReload (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.tryActivate (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_PROPERTY → BustleFeedController.BustleFeedController.commandsEvents (Runtime property descriptor)
- BustleFeedController.BustleFeedController — DECLARES_PROPERTY → BustleFeedController.BustleFeedController.statesEvents (Runtime property descriptor)
- BustleFeedController.BustleFeedController — DECLARES_PROPERTY → BustleFeedController.BustleFeedController.vehicleMechanicKey (Runtime property descriptor)
- BustleFeedController.BustleFeedController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- BustleFeedController.BustleFeedController — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- BustleFeedController.BustleFeedController — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- BustleFeedController.BustleFeedController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- BustleFeedController.BustleFeedState — DECLARES_METHOD → BustleFeedController.BustleFeedState.isSwitchState (Runtime class dictionary)
- BustleFeedController.BustleFeedState — DECLARES_METHOD → BustleFeedController.BustleFeedState.isTransition (Runtime class dictionary)
- BustleFeedController.BustleFeedState — DECLARES_PROPERTY → BustleFeedController.BustleFeedState.progress (Runtime property descriptor)
- BustleFeedController.BustleFeedState — DECLARES_PROPERTY → BustleFeedController.BustleFeedState.timeLeft (Runtime property descriptor)
- BustleFeedController.BustleFeedState — INHERITS → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState (Runtime class __bases__)
- BustleFeedController.BustleFeedState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- BustleFeedController.IMechanicCommandsComponent — DECLARES_PROPERTY → BustleFeedController.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- BustleFeedController.IMechanicCommandsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- BustleFeedController.IMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- BustleFeedController.IMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- BustleFeedController.IMechanicStatesComponent — DECLARES_METHOD → BustleFeedController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- BustleFeedController.IMechanicStatesComponent — DECLARES_PROPERTY → BustleFeedController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- BustleFeedController.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- BustleFeedController.PlayerVehicleInputPredicate — DECLARES_METHOD → BustleFeedController.PlayerVehicleInputPredicate._hasBattleStarted (Runtime class dictionary)
- BustleFeedController.PlayerVehicleInputPredicate — INHERITS → __builtin__.object (Runtime class __bases__)
- BustleFeedController.ReprInjector — DECLARES_METHOD → BustleFeedController.ReprInjector.simple (Runtime class dictionary)
- BustleFeedController.ReprInjector — DECLARES_METHOD → BustleFeedController.ReprInjector.withParent (Runtime class dictionary)
- BustleFeedController.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- BustleFeedController.ShotParams — INHERITS → __builtin__.object (Runtime class __bases__)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_PROPERTY → BustleFeedController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- BustleFeedController.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- BustleFeedController.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- BustleFeedController.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- BustleFeedController.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- BustleFeedController.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- BustleFeedController.VehicleMechanicCommand — INHERITS → enum.Enum (Runtime class __bases__)
- BustleFeedController.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- BustleFeedController.VehicleMechanicKey — DECLARES_PROPERTY → BustleFeedController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- BustleFeedController.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- BustleFeedController — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams (Instance found in module global namespace)
- BustleFeedController — IMPORTS → BigWorld (Runtime module namespace reference)
- BustleFeedController — IMPORTS → typing (Runtime module namespace reference)
- BustleFeedController — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:20Z | runtime_introspection | Read-only REPL inventory: 99 symbols and 98 relationships.
