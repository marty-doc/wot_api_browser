# StanceDanceController runtime API

- Module: StanceDanceController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:19Z
- Symbols: 85
- Resources: 0

## Runtime symbols

### StanceDanceController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "BigWorld", 
    "IMechanicCommandsComponent", 
    "IMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "ReprInjector", 
    "STANCE_DANCE_STATE", 
    "StanceDanceController", 
    "StanceDanceParams", 
    "StanceDanceState", 
    "VehicleDynamicComponent", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "_LOG_STANCE_DANCE_DEBUG", 
    "absolute_import", 
    "createMechanicCommandsEvents", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "division", 
    "getVehicleDescrMechanicParams", 
    "math_utils", 
    "typing"
  ]
}

### StanceDanceController.IMechanicCommandsComponent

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

### StanceDanceController.IMechanicCommandsComponent.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.IMechanicCommandsComponent"
}

### StanceDanceController.IMechanicComponent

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

### StanceDanceController.IMechanicState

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

### StanceDanceController.IMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.IMechanicState"
}

### StanceDanceController.IMechanicStatesComponent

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

### StanceDanceController.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.IMechanicStatesComponent"
}

### StanceDanceController.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.IMechanicStatesComponent"
}

### StanceDanceController.ReprInjector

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

### StanceDanceController.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.ReprInjector"
}

### StanceDanceController.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.ReprInjector"
}

### StanceDanceController.STANCE_DANCE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTIVE_ABILITY_FIGHT", 
    "ACTIVE_ABILITY_MASK", 
    "ACTIVE_ABILITY_TURBO", 
    "ENERGY_GAIN_MASK", 
    "ENERGY_SPD_BOOSTED", 
    "ENERGY_TIMER_ON", 
    "ENGINE_DEAD", 
    "FACTOR_BONUS_MASK", 
    "STANCE_FIGHT", 
    "STANCE_MASK", 
    "STANCE_TURBO", 
    "SWITCHING_STANCE", 
    "TURBO_PASSIVE_BONUSES_MASK"
  ], 
  "bases": []
}

### StanceDanceController.StanceDanceController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "commandsEvents", 
    "getMechanicState", 
    "onDestroy", 
    "set_abilityState", 
    "statesEvents", 
    "trySwitchStance", 
    "tryUseActiveAbility", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### StanceDanceController.StanceDanceController._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.StanceDanceController"
}

### StanceDanceController.StanceDanceController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.StanceDanceController"
}

### StanceDanceController.StanceDanceController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.StanceDanceController"
}

### StanceDanceController.StanceDanceController.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceController"
}

### StanceDanceController.StanceDanceController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.StanceDanceController"
}

### StanceDanceController.StanceDanceController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.StanceDanceController"
}

### StanceDanceController.StanceDanceController.set_abilityState

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.StanceDanceController"
}

### StanceDanceController.StanceDanceController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceController"
}

### StanceDanceController.StanceDanceController.trySwitchStance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.StanceDanceController"
}

### StanceDanceController.StanceDanceController.tryUseActiveAbility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.StanceDanceController"
}

### StanceDanceController.StanceDanceController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceController"
}

### StanceDanceController.StanceDanceParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "activeFightAccuracyBonus", 
    "activeFightAfterShotDispersionBonus", 
    "activeFightAimSpeedBonus", 
    "activeFightCost", 
    "activeFightDuration", 
    "activeFightReloadSpdBonus", 
    "activeFightStabilizeBonus", 
    "activeTurboBkwdSpdBonusKmh", 
    "activeTurboCost", 
    "activeTurboDuration", 
    "activeTurboEnginePowerBonus", 
    "activeTurboFwdSpdBonusKmh", 
    "activeTurboRammingDmgBonus", 
    "activeTurboRotationSpeedDebuff", 
    "gainEnergyTime", 
    "gainFightEnergyPoints", 
    "gainTurboEnergyBonusPoints", 
    "gainTurboEnergyPoints", 
    "gainTurboEnergySpdLimitKmh", 
    "getDefaultMechanicsMiscAttributes", 
    "impulse", 
    "maxEnergy", 
    "passiveFightEnergyBonusPerHit", 
    "passiveTurboAccuracyDebuff", 
    "passiveTurboAfterShotDispersionDebuff", 
    "passiveTurboAimSpeedDebuff", 
    "passiveTurboBkwdSpdBonusKmh", 
    "passiveTurboEnginePowerBonus", 
    "passiveTurboFwdSpdBonusKmh", 
    "passiveTurboStabilizeDebuff", 
    "timeSwitchStance"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

### StanceDanceController.StanceDanceParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.StanceDanceParams"
}

### StanceDanceController.StanceDanceParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.StanceDanceParams"
}

### StanceDanceController.StanceDanceParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.StanceDanceParams"
}

### StanceDanceController.StanceDanceState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "fromComponentStatus", 
    "getFightEnergyRatio", 
    "getTurboEnergyRatio", 
    "isActiveFightState", 
    "isActiveTurboState", 
    "isEngineDeadState", 
    "isEnoughEnergyToActivate", 
    "isFightState", 
    "isGainingEnergy", 
    "isGainingEnergyBoosted", 
    "isSwitchingState", 
    "isTransition", 
    "isTurboState", 
    "progressFight", 
    "progressTurbo", 
    "timeLeftActiveFight", 
    "timeLeftActiveTurbo", 
    "transitionTimeLeft"
  ], 
  "bases": [
    "StanceDanceController.StanceDanceState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### StanceDanceController.StanceDanceState.fromComponentStatus

- Kind: method
- Signature: (cls, status, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.StanceDanceState"
}

### StanceDanceController.StanceDanceState.getFightEnergyRatio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

### StanceDanceController.StanceDanceState.getTurboEnergyRatio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

### StanceDanceController.StanceDanceState.isActiveFightState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

### StanceDanceController.StanceDanceState.isActiveTurboState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

### StanceDanceController.StanceDanceState.isEngineDeadState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

### StanceDanceController.StanceDanceState.isEnoughEnergyToActivate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

### StanceDanceController.StanceDanceState.isFightState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

### StanceDanceController.StanceDanceState.isGainingEnergy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

### StanceDanceController.StanceDanceState.isGainingEnergyBoosted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

### StanceDanceController.StanceDanceState.isSwitchingState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

### StanceDanceController.StanceDanceState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.StanceDanceState"
}

### StanceDanceController.StanceDanceState.isTurboState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

### StanceDanceController.StanceDanceState.progressFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

### StanceDanceController.StanceDanceState.progressTurbo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

### StanceDanceController.StanceDanceState.timeLeftActiveFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

### StanceDanceController.StanceDanceState.timeLeftActiveTurbo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

### StanceDanceController.StanceDanceState.transitionTimeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

### StanceDanceController.VehicleDynamicComponent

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

### StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleMechanicCommand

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

### StanceDanceController.VehicleMechanicKey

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

### StanceDanceController.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.VehicleMechanicKey"
}

### StanceDanceController.VehicleMechanicKeys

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

### StanceDanceController._LOG_STANCE_DANCE_DEBUG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### StanceDanceController.createMechanicCommandsEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### StanceDanceController.createMechanicPrefabSpawner

- Kind: function
- Signature: (vehicle, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### StanceDanceController.createMechanicStatesEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### StanceDanceController.getVehicleDescrMechanicParams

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

- StanceDanceController.IMechanicCommandsComponent — DECLARES_PROPERTY → StanceDanceController.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- StanceDanceController.IMechanicCommandsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- StanceDanceController.IMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- StanceDanceController.IMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- StanceDanceController.IMechanicStatesComponent — DECLARES_METHOD → StanceDanceController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- StanceDanceController.IMechanicStatesComponent — DECLARES_PROPERTY → StanceDanceController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- StanceDanceController.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- StanceDanceController.IMechanicState — DECLARES_METHOD → StanceDanceController.IMechanicState.isTransition (Runtime class dictionary)
- StanceDanceController.IMechanicState — INHERITS → __builtin__.object (Runtime class __bases__)
- StanceDanceController.ReprInjector — DECLARES_METHOD → StanceDanceController.ReprInjector.simple (Runtime class dictionary)
- StanceDanceController.ReprInjector — DECLARES_METHOD → StanceDanceController.ReprInjector.withParent (Runtime class dictionary)
- StanceDanceController.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- StanceDanceController.StanceDanceController — DECLARES_METHOD → StanceDanceController.StanceDanceController._collectComponentParams (Runtime class dictionary)
- StanceDanceController.StanceDanceController — DECLARES_METHOD → StanceDanceController.StanceDanceController._onAppearanceReady (Runtime class dictionary)
- StanceDanceController.StanceDanceController — DECLARES_METHOD → StanceDanceController.StanceDanceController._onComponentAppearanceUpdate (Runtime class dictionary)
- StanceDanceController.StanceDanceController — DECLARES_METHOD → StanceDanceController.StanceDanceController.getMechanicState (Runtime class dictionary)
- StanceDanceController.StanceDanceController — DECLARES_METHOD → StanceDanceController.StanceDanceController.onDestroy (Runtime class dictionary)
- StanceDanceController.StanceDanceController — DECLARES_METHOD → StanceDanceController.StanceDanceController.set_abilityState (Runtime class dictionary)
- StanceDanceController.StanceDanceController — DECLARES_METHOD → StanceDanceController.StanceDanceController.trySwitchStance (Runtime class dictionary)
- StanceDanceController.StanceDanceController — DECLARES_METHOD → StanceDanceController.StanceDanceController.tryUseActiveAbility (Runtime class dictionary)
- StanceDanceController.StanceDanceController — DECLARES_PROPERTY → StanceDanceController.StanceDanceController.commandsEvents (Runtime property descriptor)
- StanceDanceController.StanceDanceController — DECLARES_PROPERTY → StanceDanceController.StanceDanceController.statesEvents (Runtime property descriptor)
- StanceDanceController.StanceDanceController — DECLARES_PROPERTY → StanceDanceController.StanceDanceController.vehicleMechanicKey (Runtime property descriptor)
- StanceDanceController.StanceDanceController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- StanceDanceController.StanceDanceController — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- StanceDanceController.StanceDanceController — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- StanceDanceController.StanceDanceController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- StanceDanceController.StanceDanceParams — DECLARES_METHOD → StanceDanceController.StanceDanceParams._applyMechanicsAttrs (Runtime class dictionary)
- StanceDanceController.StanceDanceParams — DECLARES_METHOD → StanceDanceController.StanceDanceParams._readMechanicsParams (Runtime class dictionary)
- StanceDanceController.StanceDanceParams — DECLARES_METHOD → StanceDanceController.StanceDanceParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- StanceDanceController.StanceDanceParams — INHERITS → items.components.shared_components.MechanicsParams (Runtime class __bases__)
- StanceDanceController.StanceDanceState — DECLARES_METHOD → StanceDanceController.StanceDanceState.fromComponentStatus (Runtime class dictionary)
- StanceDanceController.StanceDanceState — DECLARES_METHOD → StanceDanceController.StanceDanceState.isTransition (Runtime class dictionary)
- StanceDanceController.StanceDanceState — DECLARES_PROPERTY → StanceDanceController.StanceDanceState.getFightEnergyRatio (Runtime property descriptor)
- StanceDanceController.StanceDanceState — DECLARES_PROPERTY → StanceDanceController.StanceDanceState.getTurboEnergyRatio (Runtime property descriptor)
- StanceDanceController.StanceDanceState — DECLARES_PROPERTY → StanceDanceController.StanceDanceState.isActiveFightState (Runtime property descriptor)
- StanceDanceController.StanceDanceState — DECLARES_PROPERTY → StanceDanceController.StanceDanceState.isActiveTurboState (Runtime property descriptor)
- StanceDanceController.StanceDanceState — DECLARES_PROPERTY → StanceDanceController.StanceDanceState.isEngineDeadState (Runtime property descriptor)
- StanceDanceController.StanceDanceState — DECLARES_PROPERTY → StanceDanceController.StanceDanceState.isEnoughEnergyToActivate (Runtime property descriptor)
- StanceDanceController.StanceDanceState — DECLARES_PROPERTY → StanceDanceController.StanceDanceState.isFightState (Runtime property descriptor)
- StanceDanceController.StanceDanceState — DECLARES_PROPERTY → StanceDanceController.StanceDanceState.isGainingEnergy (Runtime property descriptor)
- StanceDanceController.StanceDanceState — DECLARES_PROPERTY → StanceDanceController.StanceDanceState.isGainingEnergyBoosted (Runtime property descriptor)
- StanceDanceController.StanceDanceState — DECLARES_PROPERTY → StanceDanceController.StanceDanceState.isSwitchingState (Runtime property descriptor)
- StanceDanceController.StanceDanceState — DECLARES_PROPERTY → StanceDanceController.StanceDanceState.isTurboState (Runtime property descriptor)
- StanceDanceController.StanceDanceState — DECLARES_PROPERTY → StanceDanceController.StanceDanceState.progressFight (Runtime property descriptor)
- StanceDanceController.StanceDanceState — DECLARES_PROPERTY → StanceDanceController.StanceDanceState.progressTurbo (Runtime property descriptor)
- StanceDanceController.StanceDanceState — DECLARES_PROPERTY → StanceDanceController.StanceDanceState.timeLeftActiveFight (Runtime property descriptor)
- StanceDanceController.StanceDanceState — DECLARES_PROPERTY → StanceDanceController.StanceDanceState.timeLeftActiveTurbo (Runtime property descriptor)
- StanceDanceController.StanceDanceState — DECLARES_PROPERTY → StanceDanceController.StanceDanceState.transitionTimeLeft (Runtime property descriptor)
- StanceDanceController.StanceDanceState — INHERITS → StanceDanceController.StanceDanceState (Runtime class __bases__)
- StanceDanceController.StanceDanceState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_METHOD → StanceDanceController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent — DECLARES_PROPERTY → StanceDanceController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- StanceDanceController.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- StanceDanceController.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- StanceDanceController.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- StanceDanceController.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- StanceDanceController.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- StanceDanceController.VehicleMechanicCommand — INHERITS → enum.Enum (Runtime class __bases__)
- StanceDanceController.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- StanceDanceController.VehicleMechanicKey — DECLARES_PROPERTY → StanceDanceController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- StanceDanceController.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- StanceDanceController — IMPORTS → BigWorld (Runtime module namespace reference)
- StanceDanceController — IMPORTS → math_utils (Runtime module namespace reference)
- StanceDanceController — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:19Z | runtime_introspection | Read-only REPL inventory: 85 symbols and 90 relationships.
